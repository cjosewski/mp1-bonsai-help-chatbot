# Hosted generator, cost-capped development diagnostic: Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Status:** approved by Chad on November 28, 2026 ("Approve: $5/$1 per run, $15 total
(Recommended)"), with H1 to H5 as recommended. Recorded in `docs/DECISIONS.md` ("hosted
diagnostic (Chad's decision)"), which is Task H0 Step 1.

**Goal:** Let generation call one hosted model through OpenRouter, behind an enforced cost
cap. Then use it for the diagnostic Chad chose ("Measure both first (Recommended)"):
- GPT 5.6 Sol (medium reasoning) and GPT 6 Luna each write the 30 development test slots
  with `prompts/generator-v1.1.md` and with `prompts/generator-v4.md`, using the `task-v1`
  selector;
- the stand-in grader grades them blind;
- Chad picks the generator.

**Architecture:**
- `RunConfig` accepts `hosted: true` only for an allowlisted OpenRouter endpoint, on the
  development split, with Chad's authorization string, a per-run cap, a total cap, the
  model's listed prices and a key from an environment variable.
- A new module, `hosted.py`, wraps the existing `InstructorClient` in a `CappedClient`.
  Before each request it reserves the request's worst-case cost in an append-only spend
  ledger, and it raises `CostCapReached` instead of starting a request that could pass
  either cap. After the response it settles the reservation at the cost OpenRouter
  reports, or at the worst case when no cost is reported.
- `generate.py` calls the client's preflight before it records a start, so a refused
  request never becomes an attempt.
- The CLI maps `CostCapReached` to its own exit code.
- Embeddings stay on the local embedding server.

**Tech Stack:** Python 3, Pydantic, Instructor, httpx with a mock transport in tests,
pytest. OpenRouter's OpenAI-compatible API. No new dependency.

**Spec:** the `docs/DECISIONS.md` entries of November 28, 2026: "Change of direction for
the model", "hosted endpoint (Chad's decision)", "Candidate models", the "Measure both
first" decision, and the task-matched retrieval plan.

## Decisions for Chad before any code

- **H1. Authorization and caps.** `AGENTS.md` requires Chad's authorization of a hosted
  path with an enforced cost cap.
  - **Recommended:** per-run caps of $5 (Sol) and $1 (Luna), and a total hosted cap of $15
    across all ledgers.
  - Estimate: 60 Sol items at about $0.09 each (about $5.40) plus 60 Luna items at under
    $0.01 each, so the four runs should cost about $6.
  - The authorization string, for example `"Chad 2026-11-28 hosted diagnostic"`, is
    copied into each config's `hosted_authorization` and recorded with the run.
- **H2. Reasoning effort.** Sol at `medium`, as Chad named it. **Recommended:** Luna at
  `medium` too, so the comparison is between models, not settings.
- **H3. Temperature.** These models take no temperature, so hosted configs set
  `temperature: null`, and no temperature is sent. This affects only the later judge
  plan: the judge rule "lower temperature than the generator" is settled there (Opus 4.6,
  which takes temperature, or a dated amendment). Nothing in this plan runs a judge.
- **H4. Scope.** Hosted runs are refused on the assessed split until a later plan covers
  model identity for hosted models (no file hash) and the judge. This plan is development
  diagnostics only.
- **H5. A key-level credit limit (optional, Chad's action).** Chad can also set a credit
  limit on the OpenRouter key in its dashboard, as a backstop behind the code's caps. The
  assistant never changes account settings.

## Global Constraints

- The API key comes only from the environment variable `OPENROUTER_API_KEY`, named in the
  config with `api_key_env`. `api_key_file` is refused for hosted configs. No value goes in
  any config, prompt, argument, log, ledger or commit.
- The pipeline never loads `.env`. A hosted command is started with the variable already
  exported by its own shell. The file's location is never written to the repository.
- The allowed hosted endpoint is exactly `https://openrouter.ai/api/v1`. Any other hosted
  `base_url` is refused at load.
- Requests send no attribution headers (`HTTP-Referer`, `X-Title`) and no user field.
  They carry only the prompt, the setup record and public pinned doc sections, never a
  human rating or note.
- `sampler.py`, `gate.py` and `checks.py` stay byte-identical (`test_gate_freeze`).
- Never fall back silently: a hosted config never uses the local endpoint, and a local
  config never reaches OpenRouter.
- Tests use fakes and an httpx mock transport only. No test calls a network.
- Commit as Chad Josewski, only on his word.

## Review Focus

- **A request whose worst case would pass the cap:** it is refused before its start is
  recorded, no attempt is used, the run ends `interrupted`, and the CLI exits 4. Test:
  `test_cap_refuses_before_the_start_record`.
- **A timeout or transport failure after the request was sent:** it is charged at its
  worst case, never at 0. Test: `test_unknown_outcome_is_charged_worst_case`.
- **A response without a reported cost:** charged at the worst case. Test:
  `test_missing_cost_is_charged_worst_case`.
- **The total cap across runs:** a second run's reservations count the first run's ledger.
  Test: `test_total_cap_counts_every_ledger`.
- **The key in a provider error body:** redacted, as for local endpoints. Test:
  `test_hosted_error_body_is_redacted`.

---

### Task H0: Record Chad's approval (docs only)

- [ ] **Step 1:** Add a `docs/DECISIONS.md` entry, "November 28, 2026: hosted diagnostic
  (Chad's decision)", quoting his approval and his H1 to H5 choices, with the exact caps
  and authorization string. Commit only on his word.

### Task H1: Hosted run config

**Files:**
- Modify: `src/bonsai_help/config.py` (`RunConfig`, `HOSTED_REFUSED`, `_check_endpoint`)
- Test: `tests/test_config.py`

**Interfaces:**
- Produces, on `RunConfig`:
  - `HOSTED_ENDPOINTS = ("https://openrouter.ai/api/v1",)`
  - `temperature: float | None` (None only when hosted)
  - `reasoning_effort: Literal["low", "medium", "high"] | None = None` (hosted only)
  - `price_input_usd_per_mtok: float | None` and `price_output_usd_per_mtok: float | None`
    (required and above 0 when hosted)
  - `cost_cap_usd: float | None` (required and above 0 when hosted)
  - `total_cost_cap_usd: float | None` (required when hosted, at least `cost_cap_usd`)
  - Unchanged: `hosted_authorization` (required and non-blank when hosted).
- All of these go in `public_settings()`.

- [ ] **Step 1: Write the failing tests**

```python
HOSTED = dict(
    hosted=True,
    base_url="https://openrouter.ai/api/v1",
    model="openai/gpt-6-luna",
    api_key_env="OPENROUTER_API_KEY",
    embedding_base_url="http://127.0.0.1:8081/v1",
    temperature=None,
    reasoning_effort="medium",
    hosted_authorization="Chad 2026-11-28",
    cost_cap_usd=1.0,
    total_cost_cap_usd=15.0,
    price_input_usd_per_mtok=0.10,
    price_output_usd_per_mtok=0.50,
)


def test_authorized_hosted_config_loads():
    config = make(**HOSTED)
    assert config.public_settings()["reasoning_effort"] == "medium"
    assert "OPENROUTER_API_KEY" not in json.dumps(config.public_settings())


@pytest.mark.parametrize(
    "missing",
    [
        "hosted_authorization",
        "cost_cap_usd",
        "total_cost_cap_usd",
        "price_input_usd_per_mtok",
        "price_output_usd_per_mtok",
        "embedding_base_url",
    ],
)
def test_hosted_config_without_a_required_field_is_refused(missing):
    with pytest.raises((ValidationError, HostedRefused)):
        make(**{k: v for k, v in HOSTED.items() if k != missing})


@pytest.mark.parametrize(
    "change",
    [
        {"base_url": "https://api.openai.com/v1"},
        {"split": "assessed"},
        {"api_key_env": None, "api_key_file": "k"},
        {"temperature": 0.6},
        {"enable_thinking": False},
        {"total_cost_cap_usd": 0.5},
        {"embedding_base_url": "https://openrouter.ai/api/v1"},
    ],
)
def test_hosted_config_outside_the_rules_is_refused(change):
    with pytest.raises((ValidationError, HostedRefused)):
        make(**(HOSTED | change))


def test_local_config_refuses_hosted_only_fields():
    for field in ({"temperature": None}, {"reasoning_effort": "low"}, {"cost_cap_usd": 1.0}):
        with pytest.raises(ValidationError):
            make(**field)
```

  Replace `test_hosted_true_is_refused_at_load`, which tests the old blanket refusal,
  with the tests above. Keep `test_hosted_url_without_hosted_flag_is_refused`.
- [ ] **Step 2:** Run `uv run --locked pytest tests/test_config.py -q`. Expected: the new
  tests FAIL.
- [ ] **Step 3:** Implement the validator. Hosted configs pass `_check_hosted_endpoint`
  (exact allowlist match), and the embedding endpoint still passes the local
  `_check_endpoint`. Local configs keep every current rule. `HOSTED_REFUSED` remains the
  message for a hosted config that is missing its authorization or caps.
- [ ] **Step 4:** Run the same command. Expected: PASS.
- [ ] **Step 5:** Commit with the message "Accept an authorized, capped OpenRouter config
  for development runs".

### Task H2: Request shape for hosted models

**Files:**
- Modify: `src/bonsai_help/model_client.py` (`InstructorClient.__init__` and
  `_generate_once`)
- Modify: `src/bonsai_help/collection_cli.py` (`_generator`: pass the new settings)
- Test: `tests/test_model_client.py`

**Interfaces:**
- `InstructorClient(..., temperature: float | None, reasoning_effort: str | None = None)`
- With `temperature=None`, no `temperature` key is sent.
- With `reasoning_effort`, the request adds `extra_body={"reasoning": {"effort": ...},
  "usage": {"include": True}}`, so OpenRouter reports cost in `usage.cost`. Before
  relying on those two fields, the executor checks them against OpenRouter's current API
  documentation, and records any difference in the task's commit message.

- [ ] **Step 1: Write the failing tests** (an httpx mock transport that records the JSON
  body of each request)

```python
def test_hosted_request_has_no_temperature_and_asks_for_usage():
    body = captured_request(temperature=None, reasoning_effort="medium")
    assert "temperature" not in body
    assert body["reasoning"] == {"effort": "medium"}
    assert body["usage"] == {"include": True}

def test_hosted_request_sends_no_attribution_headers():
    headers = captured_headers(temperature=None, reasoning_effort="low")
    assert not {"http-referer", "x-title"} & {h.lower() for h in headers}

def test_local_request_is_unchanged():
    body = captured_request(temperature=0.6)
    assert body["temperature"] == 0.6 and "reasoning" not in body and "usage" not in body

def test_hosted_error_body_is_redacted():   # 401 body echoing the key -> redacted text
```

- [ ] **Step 2:** Run `uv run --locked pytest tests/test_model_client.py -q`. Expected:
  the new tests FAIL.
- [ ] **Step 3:** Implement the two keyword arguments, and pass them from `_generator`.
- [ ] **Step 4:** Run the same command, then `tests/test_generation.py`. Expected: PASS.
- [ ] **Step 5:** Commit with the message "Send hosted requests without temperature, with
  reasoning effort and usage".

### Task H3: The cost-capped client and spend ledger

**Files:**
- Create: `src/bonsai_help/hosted.py`
- Modify: `src/bonsai_help/generate.py` (`run_slot`: preflight before the start record)
- Modify: `src/bonsai_help/judge.py` (`FROZEN_JUDGE_MODULES` or `RENDER_PATH_EXEMPT`, if
  the closure reaches `hosted`; with the reason given)
- Test: `tests/test_hosted.py` and `tests/test_generation.py`

**Interfaces:**
- `class CostCapReached(BaseException)`. It is a BaseException so that `generate_run`'s
  existing handler checkpoints the run as `interrupted`.
- `class CappedClient(inner, *, ledger_dir: Path, run_id: str, cap_usd: float,
  total_cap_usd: float, price_in: float, price_out: float, max_tokens: int)`, which
  provides:
  - `preflight(messages) -> None`: it computes the worst case as `ceil(chars / 3)` input
    tokens times `price_in`, plus `max_tokens` times `price_out` (both per million). If
    this run's charged plus reserved cost, plus the worst case, would pass `cap_usd`, or
    the total across every ledger in `ledger_dir` would pass `total_cap_usd`, it raises
    `CostCapReached`. Otherwise it appends a `reserved` record.
  - `generate(messages) -> AttemptResult`: it calls `inner.generate`, then appends a
    `settled` record. The charge is `usage.cost` from the raw response when present,
    otherwise the worst case.
- The ledger is `<artifact_root>/hosted-spend/<run_id>.jsonl`: fsynced appends that are
  never rewritten, with no prompt text and no key. A reservation with no settlement
  (after a hard kill) is charged at its worst case.

- [ ] **Step 1: Write the failing tests**

```python
def test_cap_refuses_before_the_start_record(tmp_path):
    # cap so low the first request's worst case passes it: generate_run raises
    # CostCapReached, starts.jsonl is empty, manifest status "interrupted"
def test_reservation_then_settlement_at_reported_cost(tmp_path):
def test_missing_cost_is_charged_worst_case(tmp_path):
def test_unknown_outcome_is_charged_worst_case(tmp_path):    # inner raises a timeout result
def test_unsettled_reservation_counts_after_a_restart(tmp_path):
def test_total_cap_counts_every_ledger(tmp_path):
def test_ledger_holds_no_prompt_text_or_key(tmp_path):
def test_local_client_has_no_preflight_and_runs_unchanged(tmp_path):
```

- [ ] **Step 2:** Run `uv run --locked pytest tests/test_hosted.py -q`. Expected: FAIL.
- [ ] **Step 3:** Implement `hosted.py`. In `run_slot`, call
  `getattr(client, "preflight", None)` with the start's input before
  `self._append(STARTS, ...)`. If `test_frozen_judge_identity_covers_the_render_path`
  shows the closure reaching `hosted`, list it with its reason.
- [ ] **Step 4:** Run `tests/test_hosted.py`, `tests/test_generation.py` and
  `tests/test_judge.py -k frozen_judge_identity`. Expected: PASS.
- [ ] **Step 5:** Commit with the message "Enforce the hosted cost cap with a reserved,
  settled spend ledger".

### Task H4: CLI wiring and exit code

**Files:**
- Modify: `src/bonsai_help/collection_cli.py` (`generate` and `collect`: wrap the client
  in `CappedClient` when `config.hosted`; map `CostCapReached` to exit 4)
- Modify: `README.md` (exit codes, the hosted path, credentials)
- Test: `tests/test_cli_generation.py`

- [ ] **Step 1: Write the failing tests:** `test_cli_hosted_cap_exits_4`, and
  `test_cli_hosted_without_key_variable_exits_2` (the key variable is unset, and nothing is
  written).
- [ ] **Step 2:** Run them. Expected: FAIL.
- [ ] **Step 3:** Implement the wiring. The error line names the cap and the run, never a
  key or a path outside `runs/`.
- [ ] **Step 4:** Run the CLI test file. Expected: PASS. Then run the full suite with no
  local model loaded (the four `AGENTS.md` verification commands). Expected: all pass.
- [ ] **Step 5:** Commit with the message "Wire the capped hosted client into generate and
  collect".

## The diagnostic (after H0 to H4; development runs under the approved caps)

1. Make four git-ignored configs (`config/run.hosted-<model>-<prompt>.local.json`). Each
   is a copy of the v4 development config with:
   - `hosted: true`, the OpenRouter `base_url`, `api_key_env: OPENROUTER_API_KEY`;
   - `embedding_api_key_file` set to the local servers' key file (the security review: the
     hosted key never goes to the embedding server), and `api_key_file` removed;
   - `model` (`openai/gpt-5.6-sol` or `openai/gpt-6-luna`), `reasoning_effort: medium`,
     `temperature: null`;
   - the listed prices (Sol $4 / $20, Luna $0.10 / $0.50 per million tokens);
   - the H1 caps and the authorization string pinned in `config.HOSTED_AUTHORIZATION`;
   - `selector: task-v1`, `seed: 2027`, the development split;
   - `prompt_path`: v1.1 or v4. A fresh v4 copy is recorded with its SHA-256, since
     `prompts/generator-v4.md` is not yet committed.
2. With the local embedding server up and `OPENROUTER_API_KEY` exported in that shell
   only, run `generate --count 30` and then `gate` for each config. New run ids:
   `development-hosted-sol-v1-1`, `-sol-v4`, `-luna-v1-1` and `-luna-v4`.
3. Grade all four blind with the stand-in grader (the generator is GPT and the grader is
   Claude, so it is not grading its own family). Report, per run:
   - overall pass, per-dimension failures, gate retention, spend;
   - per-slot D1 on the 10 hard slots.
4. The choice rule, shown to Chad and decided by him:
   - prefer the model whose v1.1 run fails overall on at least 15% of slots (an honest
     baseline);
   - and whose v4 run passes the most, with room to reach 80%.

   The stand-in grader understates Chad's passes, so this ranks the models and does not
   predict assessed figures.
5. Log the four runs, the spend and Chad's choice in `docs/DECISIONS.md`, with an
   iteration-log row.

## Later plans (not in this one)

- The Opus judge: the model id; the temperature rule (H3); a prompt without human ratings,
  since judge v2's examples hold Chad's decisions; Phase A on the existing frozen labels,
  under new budget and selection rules.
- Hosted model identity on the assessed split.
- The Stage 3 pre-registration of the task-matched retrieval plan.
