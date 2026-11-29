"""The hosted path's enforced cost cap: a client wrapper and an append-only spend ledger.

Chad authorized one hosted path on November 28, 2026 (`docs/DECISIONS.md`, "hosted
diagnostic"): OpenRouter, for development runs, with a cap per run and a cap over every
hosted run. `CappedClient` enforces both:

- `preflight(messages)` is called by generation before it records a start. Holding a lock
  over the ledger directory, it reserves the request's worst case: its input estimated at
  one token per 3 characters (with a fixed allowance for the schema and message overhead),
  and `max_tokens` of output (reasoning tokens count against `max_tokens`), at the
  config's listed prices. It raises `CostCapReached` instead if that reservation could take
  this run past its cap or every ledger past the total cap. A refused request is never
  started.
- `generate(messages)` calls the wrapped client and settles the reservation:
  - with plausible usage in the response, at the larger of the reported `usage.cost` and
    the cost of the reported tokens at the listed prices, because the docs give
    `usage.cost` in credits, not dollars;
  - with no usage, or unreadable or implausible usage, at the worst case, except a request
    OpenRouter refused with HTTP 402 or 429 and no usage, which never ran and is settled
    at $0.
- One reservation backs exactly one request. A reservation with no settlement (the call
  raised, or the process was killed) counts at its worst case.

The ledger is `<artifact_root>/hosted-spend/<run or collection id>.jsonl`. Each record is
an fsynced append that is never rewritten, and it holds amounts, token counts and ids:
never prompt text, response text or a credential. A line that is not a ledger record is a
ValueError to inspect, never something to repair.
"""

from __future__ import annotations

import fcntl
import hashlib
import json
import math
import os
import uuid
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

from bonsai_help.model_client import AttemptResult
from bonsai_help.tracing import now

SPEND_DIR = "hosted-spend"
LOCK = ".ledger.lock"
CHARS_PER_TOKEN = 3
# Characters sent beyond the messages' content: Instructor's JSON-mode preamble and the
# output schema (about 1,800), role and message overhead, with a margin.
REQUEST_OVERHEAD_CHARS = 4000
# OpenRouter refuses these before any generation: out of credits (402) or rate-limited
# (429). With no usage in the body, the request ran nowhere and is settled at $0 (Chad,
# November 28, 2026). Every other response without usage stays at its worst case.
REFUSED_CODES = (402, 429)


class CostCapReached(BaseException):
    """A request could pass a hosted cost cap; it is refused before it starts.

    A BaseException, so generation's handler checkpoints the run as `interrupted`, as for
    Ctrl-C, and the CLI reports it with its own exit code.
    """


def worst_case_usd(
    messages: list[dict[str, str]], max_tokens: int, price_in: float, price_out: float
) -> float:
    chars = REQUEST_OVERHEAD_CHARS + sum(len(m.get("content") or "") for m in messages)
    tokens_in = math.ceil(chars / CHARS_PER_TOKEN)
    return (tokens_in * price_in + max_tokens * price_out) / 1_000_000


def ledger_spend(path: Path) -> float:
    """A ledger's spend: settled charges, plus unsettled reservations at their worst case."""
    if not path.exists():
        return 0.0
    reserved: dict[str, float] = {}
    settled: dict[str, float] = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        try:
            record = json.loads(line)
            event, rid = record["event"], record["reservation_id"]
            key = "worst_case_usd" if event == "reserved" else "charged_usd"
            amount = float(record[key])
            if event not in ("reserved", "settled") or not math.isfinite(amount) or amount < 0:
                raise ValueError(event)
        except (ValueError, KeyError, TypeError) as error:
            raise ValueError(
                f"spend ledger {path.name} line {number} is not a ledger record; "
                "preserve and inspect it"
            ) from error
        (reserved if event == "reserved" else settled)[rid] = amount
    return sum(settled.get(rid, worst) for rid, worst in reserved.items())


def total_spend(ledger_dir: Path) -> float:
    if not ledger_dir.is_dir():
        return 0.0
    return sum(ledger_spend(p) for p in sorted(ledger_dir.glob("*.jsonl")))


def _count(value: Any) -> int | None:
    if isinstance(value, int) and not isinstance(value, bool) and value >= 0:
        return value
    return None


class CappedClient:
    """Wraps a model client; every request is reserved, capped and settled in the ledger."""

    def __init__(
        self,
        inner: Any,
        *,
        ledger_dir: Path,
        run_id: str,
        cap_usd: float,
        total_cap_usd: float,
        price_in: float,
        price_out: float,
        max_tokens: int,
    ) -> None:
        values = (cap_usd, total_cap_usd, price_in, price_out)
        if not all(math.isfinite(v) and v > 0 for v in values):
            raise ValueError("caps and prices must be positive")
        if total_cap_usd < cap_usd:
            raise ValueError("the total cap must be at least the run cap")
        self._inner = inner
        self._dir = ledger_dir
        self._path = ledger_dir / f"{run_id}.jsonl"
        self._run_id = run_id
        self._cap = cap_usd
        self._total_cap = total_cap_usd
        self._price_in = price_in
        self._price_out = price_out
        self._max_tokens = max_tokens
        self._pending: tuple[str, float, str] | None = None

    def _append(self, record: dict) -> None:
        self._dir.mkdir(parents=True, exist_ok=True)
        with self._path.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(record, sort_keys=True) + "\n")
            stream.flush()
            os.fsync(stream.fileno())

    @contextmanager
    def _locked(self) -> Iterator[None]:
        """One process at a time checks and reserves across every ledger in the directory."""
        self._dir.mkdir(parents=True, exist_ok=True)
        with (self._dir / LOCK).open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(lock, fcntl.LOCK_UN)

    def preflight(self, messages: list[dict[str, str]]) -> None:
        """Reserve this request's worst case, or refuse it before it starts."""
        digest = hashlib.sha256(json.dumps(messages, sort_keys=True).encode()).hexdigest()
        if self._pending is not None:
            if self._pending[2] != digest:
                raise ValueError("a hosted reservation backs exactly one request")
            return
        worst = worst_case_usd(messages, self._max_tokens, self._price_in, self._price_out)
        with self._locked():
            run_spend = ledger_spend(self._path)
            if run_spend + worst > self._cap:
                raise CostCapReached(
                    f"hosted cost cap: run {self._run_id} has spent or reserved "
                    f"${run_spend:.4f}, and the next request could cost up to ${worst:.4f}, "
                    f"past its cap of ${self._cap:.2f}; nothing was sent"
                )
            spend = total_spend(self._dir)
            if spend + worst > self._total_cap:
                raise CostCapReached(
                    f"hosted cost cap: all hosted runs have spent or reserved ${spend:.4f}, "
                    f"and the next request could cost up to ${worst:.4f}, past the total cap "
                    f"of ${self._total_cap:.2f}; nothing was sent"
                )
            reservation_id = str(uuid.uuid4())
            self._append(
                {
                    "event": "reserved",
                    "reservation_id": reservation_id,
                    "run_id": self._run_id,
                    "timestamp": now(),
                    "worst_case_usd": worst,
                }
            )
        self._pending = (reservation_id, worst, digest)

    def _charge(self, raw: Any, worst: float) -> dict[str, Any]:
        usage = raw.get("usage") if isinstance(raw, dict) else None
        error = raw.get("error") if isinstance(raw, dict) else None
        code = error.get("code") if isinstance(error, dict) else None
        if usage is None and type(code) is int and code in REFUSED_CODES:
            return {"basis": "refused", "charged_usd": 0.0, "status_code": code}
        if not isinstance(usage, dict):
            return {"basis": "worst_case", "charged_usd": worst}
        tokens_in = _count(usage.get("prompt_tokens"))
        tokens_out = _count(usage.get("completion_tokens"))
        if (
            tokens_in is None
            or tokens_out is None
            or tokens_in > 10 * self._max_tokens + 2_000_000
            or tokens_out > 10 * self._max_tokens
        ):
            return {"basis": "worst_case", "charged_usd": worst}
        by_tokens = (tokens_in * self._price_in + tokens_out * self._price_out) / 1_000_000
        reported = usage.get("cost")
        valid = (
            isinstance(reported, (int, float))
            and not isinstance(reported, bool)
            and math.isfinite(reported)
            and 0 <= reported < 1_000_000
        )
        return {
            "basis": "usage",
            "charged_usd": max(by_tokens, float(reported)) if valid else by_tokens,
            "prompt_tokens": tokens_in,
            "completion_tokens": tokens_out,
            "reported_cost": float(reported) if valid else None,
        }

    def generate(self, messages: list[dict[str, str]]) -> AttemptResult:
        self.preflight(messages)
        reservation_id, worst, _ = self._pending
        # One reservation backs one request: if the call raises, it stays unsettled and
        # counts at its worst case, and the next request makes its own reservation.
        self._pending = None
        result = self._inner.generate(messages)
        self._append(
            {
                "event": "settled",
                "reservation_id": reservation_id,
                "run_id": self._run_id,
                "timestamp": now(),
            }
            | self._charge(result.raw_response, worst)
        )
        return result

    def close(self) -> None:
        close = getattr(self._inner, "close", None)
        if close is not None:
            close()

    def __enter__(self) -> CappedClient:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()
