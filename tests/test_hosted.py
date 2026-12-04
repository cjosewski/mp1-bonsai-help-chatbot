"""The hosted cost cap: reservation, settlement, refusal before a start, and the ledger."""

from __future__ import annotations

import json

import pytest
from fakes import FAKE_BASE_URL, FAKE_KEY, FAKE_MODEL
from test_generation import FakeClient, execute, ledger, run_dir

from bonsai_help import hosted
from bonsai_help.config import RunConfig
from bonsai_help.hosted import CappedClient, CostCapReached
from bonsai_help.model_client import AttemptResult

MESSAGES = [{"role": "system", "content": "x" * 3000}, {"role": "user", "content": "y" * 300}]
PRICE_IN, PRICE_OUT, MAX_TOKENS = 4.0, 20.0, 2000
# 3,300 characters of messages plus 4,000 of overhead -> 2,434 input tokens.
WORST = (2434 * PRICE_IN + MAX_TOKENS * PRICE_OUT) / 1_000_000


class Inner:
    """Returns a fixed raw response; counts calls."""

    def __init__(self, raw=None, error=None):
        self.raw, self.error, self.calls = raw, error, 0

    def generate(self, messages):
        self.calls += 1
        return AttemptResult(None, self.raw, self.error, "Synthetic" if self.error else None, "m")


def capped(tmp_path, inner, *, cap=1.0, total=15.0, run_id="run-a", max_tokens=MAX_TOKENS):
    return CappedClient(
        inner,
        ledger_dir=tmp_path / "hosted-spend",
        run_id=run_id,
        cap_usd=cap,
        total_cap_usd=total,
        price_in=PRICE_IN,
        price_out=PRICE_OUT,
        max_tokens=max_tokens,
    )


def records(tmp_path, run_id="run-a"):
    path = tmp_path / "hosted-spend" / f"{run_id}.jsonl"
    return [json.loads(line) for line in path.read_text().splitlines()]


def test_worst_case_estimate():
    assert hosted.worst_case_usd(MESSAGES, MAX_TOKENS, PRICE_IN, PRICE_OUT) == pytest.approx(WORST)


def test_reservation_then_settlement_at_the_larger_of_reported_and_token_cost(tmp_path):
    usage = {"prompt_tokens": 1000, "completion_tokens": 500, "cost": 0.5}
    client = capped(tmp_path, Inner(raw={"usage": usage}))
    client.generate(MESSAGES)
    reserved, settled = records(tmp_path)
    assert reserved["event"] == "reserved" and reserved["worst_case_usd"] == pytest.approx(WORST)
    assert settled["reservation_id"] == reserved["reservation_id"]
    assert settled["basis"] == "usage" and settled["charged_usd"] == 0.5
    low = {"prompt_tokens": 1000, "completion_tokens": 500, "cost": 0.0001}
    client = capped(tmp_path, Inner(raw={"usage": low}), run_id="run-b")
    client.generate(MESSAGES)
    by_tokens = (1000 * PRICE_IN + 500 * PRICE_OUT) / 1_000_000
    assert records(tmp_path, "run-b")[1]["charged_usd"] == pytest.approx(by_tokens)


@pytest.mark.parametrize(
    "raw",
    [None, "not json", {"id": "x"}, {"usage": {"prompt_tokens": "many"}}],
)
def test_missing_or_unreadable_usage_is_charged_worst_case(tmp_path, raw):
    capped(tmp_path, Inner(raw=raw)).generate(MESSAGES)
    settled = records(tmp_path)[1]
    assert settled["basis"] == "worst_case" and settled["charged_usd"] == pytest.approx(WORST)


@pytest.mark.parametrize("code", [402, 429])
def test_a_refused_request_settles_at_zero(tmp_path, code):
    # OpenRouter refused it before any generation (Chad, November 28, 2026).
    raw = {"error": {"message": "synthetic refusal", "code": code}}
    capped(tmp_path, Inner(raw=raw, error="Error code")).generate(MESSAGES)
    settled = records(tmp_path)[1]
    assert settled["basis"] == "refused" and settled["charged_usd"] == 0.0
    assert settled["status_code"] == code


@pytest.mark.parametrize(
    "raw",
    [
        {"error": {"message": "server error", "code": 500}},
        {"error": {"message": "refused", "code": 402}, "usage": {"prompt_tokens": "x"}},
        {"error": {"message": "refused", "code": "402"}},
        {"error": "402"},
    ],
)
def test_other_errors_stay_at_worst_case(tmp_path, raw):
    capped(tmp_path, Inner(raw=raw, error="Error code")).generate(MESSAGES)
    settled = records(tmp_path)[1]
    assert settled["basis"] == "worst_case" and settled["charged_usd"] == pytest.approx(WORST)


def test_unknown_outcome_is_charged_worst_case(tmp_path):
    capped(tmp_path, Inner(raw=None, error="timed out")).generate(MESSAGES)
    assert records(tmp_path)[1]["charged_usd"] == pytest.approx(WORST)


def test_unsettled_reservation_counts_after_a_restart(tmp_path):
    client = capped(tmp_path, Inner())
    client.preflight(MESSAGES)  # then a hard kill: no settlement
    assert hosted.ledger_spend(tmp_path / "hosted-spend" / "run-a.jsonl") == pytest.approx(WORST)


def test_run_cap_refuses_without_calling_the_model(tmp_path):
    inner = Inner(raw=None)  # settled at its worst case
    client = capped(tmp_path, inner, cap=WORST * 1.5)
    client.generate(MESSAGES)
    with pytest.raises(CostCapReached, match="past its cap"):
        client.generate(MESSAGES)
    assert inner.calls == 1
    # The refused request left no reservation.
    assert [r["event"] for r in records(tmp_path)] == ["reserved", "settled"]


def test_run_cap_refuses_a_first_request_that_does_not_fit(tmp_path):
    inner = Inner()
    with pytest.raises(CostCapReached, match="nothing was sent"):
        capped(tmp_path, inner, cap=WORST / 2).generate(MESSAGES)
    assert inner.calls == 0
    assert not (tmp_path / "hosted-spend" / "run-a.jsonl").exists()


def test_total_cap_counts_every_ledger(tmp_path):
    capped(tmp_path, Inner(raw=None), run_id="earlier").generate(MESSAGES)  # charged WORST
    inner = Inner()
    with pytest.raises(CostCapReached, match="total cap"):
        capped(tmp_path, inner, cap=WORST * 1.5, total=WORST * 1.5, run_id="later").generate(
            MESSAGES
        )
    assert inner.calls == 0


def test_ledger_holds_no_prompt_text_response_text_or_key(tmp_path):
    raw = {"choices": [{"message": {"content": "SYNTHETIC-RESPONSE-TEXT"}}], "usage": {}}
    messages = [{"role": "user", "content": f"SYNTHETIC-PROMPT-TEXT {FAKE_KEY}"}]
    capped(tmp_path, Inner(raw=raw)).generate(messages)
    text = (tmp_path / "hosted-spend" / "run-a.jsonl").read_text()
    assert "SYNTHETIC" not in text and FAKE_KEY not in text


@pytest.mark.parametrize("bad", [{"cap": 0}, {"total": -1}, {"cap": 2.0, "total": 1.0}])
def test_bad_caps_are_refused(tmp_path, bad):
    with pytest.raises(ValueError):
        capped(tmp_path, Inner(), **bad)


@pytest.mark.parametrize(
    "usage",
    [
        {"prompt_tokens": 10**400, "completion_tokens": 1, "cost": 0.1},
        {"prompt_tokens": 1, "completion_tokens": 10**6, "cost": 0.1},
        {"prompt_tokens": True, "completion_tokens": 1},
        {"prompt_tokens": -1, "completion_tokens": 1},
    ],
)
def test_implausible_usage_settles_at_worst_case_without_raising(tmp_path, usage):
    capped(tmp_path, Inner(raw={"usage": usage})).generate(MESSAGES)
    settled = records(tmp_path)[1]
    assert settled["basis"] == "worst_case" and settled["charged_usd"] == pytest.approx(WORST)


def test_huge_or_bad_reported_cost_falls_back_to_tokens(tmp_path):
    usage = {"prompt_tokens": 10, "completion_tokens": 10, "cost": float("inf")}
    capped(tmp_path, Inner(raw={"usage": usage})).generate(MESSAGES)
    settled = records(tmp_path)[1]
    assert settled["charged_usd"] == pytest.approx((10 * PRICE_IN + 10 * PRICE_OUT) / 1e6)


@pytest.mark.parametrize(
    "line",
    [
        '{"event": "reserved", "reservation',
        '{"items": 1}',
        '{"event": "other", "reservation_id": "x", "charged_usd": 1}',
    ],
)
def test_a_line_that_is_not_a_ledger_record_is_refused_for_inspection(tmp_path, line):
    folder = tmp_path / "hosted-spend"
    folder.mkdir()
    (folder / "other.jsonl").write_text(line + "\n")
    with pytest.raises(ValueError, match="other.jsonl line 1"):
        capped(tmp_path, Inner()).generate(MESSAGES)
    assert (folder / "other.jsonl").read_text() == line + "\n"


def test_a_reservation_backs_exactly_one_request(tmp_path):
    client = capped(tmp_path, Inner())
    client.preflight(MESSAGES)
    with pytest.raises(ValueError, match="exactly one request"):
        client.preflight([{"role": "user", "content": "another request"}])


class Raising(Inner):
    def generate(self, messages):
        self.calls += 1
        raise KeyboardInterrupt


def test_a_raising_call_leaves_its_reservation_at_worst_case_and_the_next_one_is_capped(tmp_path):
    client = capped(tmp_path, Raising(), cap=WORST * 1.5)
    with pytest.raises(KeyboardInterrupt):
        client.generate(MESSAGES)
    with pytest.raises(CostCapReached):  # the first stays counted; no free pass
        client.generate(MESSAGES)
    assert [r["event"] for r in records(tmp_path)] == ["reserved"]


def test_reservations_take_the_directory_lock(tmp_path):
    capped(tmp_path, Inner()).preflight(MESSAGES)
    assert (tmp_path / "hosted-spend" / hosted.LOCK).exists()


# Through generation: the cap refuses before the start record.


@pytest.fixture
def config(tmp_path):
    return RunConfig.model_validate(
        {
            "base_url": FAKE_BASE_URL,
            "model": FAKE_MODEL,
            "embedding_model": "synthetic-embedding",
            "seed": 7,
            "artifact_root": str(tmp_path / "runs"),
        }
    )


def test_cap_refuses_before_the_start_record(config, tmp_path):
    client = CappedClient(
        FakeClient(),
        ledger_dir=tmp_path / "hosted-spend",
        run_id="test-run",
        cap_usd=1e-9,
        total_cap_usd=1e-9,
        price_in=PRICE_IN,
        price_out=PRICE_OUT,
        max_tokens=MAX_TOKENS,
    )
    with pytest.raises(CostCapReached):
        execute(config, client)
    assert ledger(config, "starts.jsonl") == []
    manifest = json.loads((run_dir(config) / "manifest.json").read_text())
    assert manifest["status"] == "interrupted"


def test_capped_run_reserves_and_settles_every_attempt(config, tmp_path):
    client = CappedClient(
        FakeClient(),
        ledger_dir=tmp_path / "hosted-spend",
        run_id="test-run",
        cap_usd=10.0,
        total_cap_usd=10.0,
        price_in=PRICE_IN,
        price_out=PRICE_OUT,
        max_tokens=MAX_TOKENS,
    )
    execute(config, client)
    events = records(tmp_path, "test-run")
    starts = ledger(config, "starts.jsonl")
    assert [e["event"] for e in events] == ["reserved", "settled"] * len(starts)


def test_local_client_has_no_preflight_and_runs_unchanged(config):
    assert not hasattr(FakeClient(), "preflight")
    manifest = execute(config)
    assert manifest["status"] == "complete"


def test_hosted_development_labels_need_only_the_provider_model_id(monkeypatch):
    # A hosted model has no file to hash; hosted runs are development-only by config rule.
    from test_config import HOSTED

    from bonsai_help import generate

    corrected = RunConfig.model_validate(
        HOSTED
        | {
            "purpose": "corrected",
            "prompt_variant": "corrected",
            "seed": 7,
            "embedding_model": "synthetic-embedding",
            "model_identity": "openai/gpt-6-luna",
        }
    )
    generate.check_assessed(corrected)  # no model_sha256, no refusal
    with pytest.raises(ValueError, match="model_identity"):
        generate.check_assessed(corrected.model_copy(update={"model_identity": None}))
    with pytest.raises(ValueError, match="model_identity"):
        generate.check_assessed(corrected.model_copy(update={"model_identity": "other"}))
    local = RunConfig.model_validate(
        {
            "base_url": FAKE_BASE_URL,
            "model": FAKE_MODEL,
            "embedding_model": "e",
            "seed": 7,
            "purpose": "corrected",
            "prompt_variant": "corrected",
            "model_identity": "m",
        }
    )
    with pytest.raises(ValueError, match="model_sha256"):
        generate.check_assessed(local)
