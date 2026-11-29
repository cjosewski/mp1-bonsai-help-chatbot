# Task-matched retrieval: Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Status:**
- Approved by Chad on November 28, 2026 ("Approve the plan with your recommendations on A
  through E"). Revised after the independent review (Review fixes, at the end).
- At 17:10 EST Chad chose "GPT generator, Opus judge (Recommended)", which supersedes C, D
  and E (below). The hosted generator and judge get their own plan.

**Goal:** Offer the generator sections that belong to one task, instead of a random draw.
The selector is model-independent. It is measured first with the local Qwen model, as a
free diagnostic, and then used with the hosted generator.

**Architecture:**
- A new module, `retrieval.py`, adds a second section selector, `task-v1`, beside the
  random one. `sampler.py` stays byte-identical.
- A new `RunConfig.selector` field chooses between them. Its default, `random-v1`, keeps
  every existing config's draw unchanged.
- `generate._plan` dispatches on the field.
- Section text, ids, `CitedSection` records, the gate and the checks are unchanged. Every
  later stage reads `task-v1` sections exactly as it reads random ones.

**Tech Stack:** Python 3, Pydantic, pytest, `uv run --locked`. BM25 comes from
`docs_index.bm25_scores`, which already exists. No new dependency and no embeddings in
selection.

**Spec:** the November 28, 2026 entries in `docs/DECISIONS.md`. These are "is the cap the
model or the offered sections?", the stronger-model check, and Chad's "Both, one plan". The
evidence behind them is the slot analysis: D1 failures stay with slots that were offered
reference fragments, and the strong model fails D1 on 6 of the 10 hard slots.

## Chad's decisions

A and B were approved as recommended. C, D and E were superseded at 17:10 EST, and their
text is kept for the record.

- **A. Scope amendment.**
  - The plan's §7 Step 6 and `AGENTS.md` say Phase B is one change to the generation
    prompt. Retrieval, and possibly the model, become part of the corrected pipeline. This
    supersedes his November 27 choice "Prompt only (Recommended)" and the B5 gate-freeze
    call as far as section selection goes. It also supersedes, by B and Task 3:
    - the `AGENTS.md` line "B8 changes no module in `judge.FROZEN_JUDGE_MODULES`";
    - his November 27 "Mixed blind, reuse baseline (Recommended)", because B1 builds a
      new baseline;
    - his November 27 "Seed 2026" for the next assessed collection. The new collections get
      new seeds, set in the Stage 3 pre-registration.
  - `sampler.py`, `gate.py` and `checks.py` stay byte-identical, so `test_gate_freeze`
    keeps passing.
  - No threshold changes.
- **B. Baseline for the assessed comparison.** These are the two designs.
  - **B1 (recommended):** regenerate a v1.1 baseline under the final selector (and model).
    The arms then differ by the prompt only, as in B8 and v2. Risk: baseline failure may
    fall, and below 15% it is reported honestly, never planted.
  - **B2:** reuse the 30 unlabeled items of `baseline-2026-11-26-cohort-1` (random
    selector, v1.1). The arms then differ in prompt, selector and maybe model, so the ratio
    measures all of them together. It uses up the last baseline round.
- **C. Judge for the assessed comparison (superseded: the judge becomes hosted Opus).**
  - Task 3 edits `generate.py` and adds `retrieval` to `judge.FROZEN_JUDGE_MODULES`. From
    then on, `judge --frozen-judge b8-judge-v2` refuses on a module mismatch.
  - The judge's prompt, config and examples do not change, and neither does how it
    renders an item: section text still comes from `sampler.section_texts`.
  - The options:
    - **C1 (recommended):** a dated re-freeze of judge v2's identity under the new code,
      with the same prompt, config and examples. That is a small, separate plan, written
      only when the assessed round is near.
    - **C2:** run judge v2 without `--frozen-judge`, and disclose by hand that Phase A was
      not met.
  - Either way, reports still say Phase A was not met.
- **D. Stage-2 trigger (superseded: the generator becomes a hosted GPT model).** A review
  finding stands for any later trigger: 16 of 20 meets the 80% overall target, but never
  the strict improvement ratio against a baseline that fails 20 of 20, which needs at
  least 17. Original text: after Stage 1, Chad labels 20 development items made with
  `task-v1` and the current best prompt.
  - **Recommended:** if they pass overall on fewer than 16 of 20 (80%), Stage 2 runs.
    Otherwise Qwen stays.
  - The stand-in grader steers the comparison but never sets the trigger.
- **E. Stage-2 model (superseded: a hosted GPT generator).** The original text
  recommended a larger non-Llama local model. The code refuses only the same model as the
  judge, not its family, so the family rule was policy and was not enforced.

## Global Constraints

- `src/bonsai_help/sampler.py`, `gate.py` and `checks.py` stay byte-identical. The test
  `tests/test_gate_freeze.py::test_gate_files_unchanged_until_phase_b` must keep passing
  untouched.
- `config/doc-sources.json`, `config/doc-manifest.json`, the fixture slice,
  `reference/setup-profiles.json` and `reference/lexicons/*` are unchanged. Editing them
  makes `batch_recorded_checks` refuse every existing collection.
- Section ids keep the form `<source>:<path>#L<first>-L<last>`, from `split_page` records.
  Selection returns `list[CitedSection]`.
- The limits are the same as the random selector, so only how sections are chosen changes:
  at most `MAX_BONSAI = 2` Bonsai sections and `MAX_MANUAL = 1` Manual section, within
  `WORD_BUDGET = 1200` words. Eligibility is `sampler._eligible`.
- Selection is deterministic in the seed, the slot's category, version line and rank, and
  the pool, with no model or embedding call.
- `selector` defaults to `"random-v1"`, so an existing config draws exactly what it drew
  before.
- Commit as Chad Josewski. No commit without Chad's word. Never commit `runs/`, `data/` or
  local configs.
- While a local model runs, run only targeted tests here and the full suite elsewhere (the
  November 26 working rule).

## Review Focus

- **VL-older categories with no Manual pages** (`blender-manual-4-5` lists only
  `model_exploration` and `files_versions_troubleshooting`): selection returns Bonsai
  sections only and never raises. Test: `test_no_manual_pool_gives_bonsai_only`.
- **A pool with no numbered procedure** (for example VL-older `model_exploration`, which
  has bullet lists but no numbered steps): selection falls back by tier and never raises.
  Tests on constructed pools: `test_falls_back_to_tier_2`, `test_falls_back_to_tier_3`.
- **Many slots, few procedure sections:** anchors go through the tiers in order and
  repeat only after the whole pool on that version line is used up. A 70-slot batch gets
  70 distinct offered sets, 40 of them anchored on a numbered procedure (seed 2027). The
  near-duplicate gate stays as it is, and Stage 1 reports retention honestly. Tests:
  `test_anchors_go_through_the_tiers_in_order`, `test_anchors_do_not_repeat_within_a_batch`
  and `test_distinct_offered_sets`.
- **An anchor near the budget, or a Manual pool with no shared terms:** no companion past
  1,200 words, and no Manual section at score 0. Tests on constructed pools:
  `test_budget_holds_with_a_long_anchor`, `test_manual_needs_term_overlap`.
- **A run config without `selector`** (every existing config): it loads as `random-v1`,
  and its draw is byte-identical to before. Tests: `test_selector_defaults_to_random` and
  `test_random_selector_draw_unchanged`.

---

### Task 0: Record Chad's amendment (docs only)

**Files:**
- Modify: `docs/DECISIONS.md` (new dated entry at the end of the November 28 section)

- [x] **Step 1 (done, November 28, 2026, uncommitted):** Write the entry "November 28, 2026: retrieval amendment (Chad's
  decision)". Quote Chad's approval and his choices on A to E verbatim, and link this plan.
  List what it supersedes ("Prompt only", and the B5 gate-freeze call as far as section
  selection goes) and what stays: thresholds, `sampler.py`, `gate.py`, `checks.py`, the
  fixture slice, and the rule that Phase A was not met.
- [ ] **Step 2:** Commit only on Chad's word. The working tree also holds about 560
  uncommitted lines of November 27 and 28 entries. Commit those first, with their own
  message, then this entry together with this plan file, which it links.

### Task 1: `selector` in the run config

**Files:**
- Modify: `src/bonsai_help/config.py` (`RunConfig`, about line 65; judge-exempt module)
- Test: `tests/test_config.py`

**Interfaces:**
- Produces: `RunConfig.selector: Literal["random-v1", "task-v1"] = "random-v1"`, included in
  `public_settings()` and therefore in the run identity.

- [ ] **Step 1: Write the failing tests**

```python
def test_selector_defaults_to_random():
    config = make()  # the file's existing helper
    assert config.selector == "random-v1"
    assert config.public_settings()["selector"] == "random-v1"


def test_selector_accepts_task_v1_and_refuses_others():
    assert make(selector="task-v1").selector == "task-v1"
    with pytest.raises(ValidationError):
        make(selector="bm25")
```

- [ ] **Step 2:** Run `uv run --locked pytest tests/test_config.py -k selector -q`.
  Expected: FAIL (unknown field).
- [ ] **Step 3:** Add the field after `seed`, with a comment: "which section selector plans
  each slot (`retrieval.py`); the default keeps the random draw".
- [ ] **Step 4:** Run the same command. Expected: PASS. Then run
  `uv run --locked pytest tests/test_config.py -q`. Expected: all pass.
- [ ] **Step 5:** Commit `src/bonsai_help/config.py tests/test_config.py` with the message
  "Add the run config's section selector field".

### Task 2: The `task-v1` selector

**Files:**
- Create: `src/bonsai_help/retrieval.py`
- Test: `tests/test_retrieval.py` (committed fixture slice only)

**Interfaces:**
- Consumes, from `sampler` (unchanged): `fixture_sections`, `_eligible`, `_rng`, `Slot`,
  `SamplerError`, `WORD_BUDGET`, `MAX_BONSAI`, `MAX_MANUAL`. From `docs_index`:
  `bm25_scores` and `word_count`.
- Produces:
  - `SELECTORS = ("random-v1", "task-v1")`
  - `step_lines(text: str) -> int`
  - `select_task_sections(slot: Slot, seed: int, *, rank: int, config: DocSources, profiles: SetupProfiles, fixtures_dir: Path) -> list[CitedSection]`.
    Here `rank` is the number of earlier slots in the same plan with the same category and
    version line, from 0.
  - `select_sections(selector: str, slot, seed, *, rank, config, profiles, fixtures_dir) -> list[CitedSection]`,
    which dispatches to `sampler.sample_sections` for `"random-v1"` and ignores `rank`.
  - `plan_ranks(slots: Sequence[Slot]) -> list[int]`: each slot's `rank`, in plan order.

The rule, in the module docstring and tested below:
1. **Pool.** The pool is the records eligible for the slot's category (`sampler._eligible`)
   from the slot's version line: its Bonsai docs source and its Manual source, sorted by
   `id`.
2. **Anchor.** One Bonsai section within the budget. Sections fall in three tiers:
   - tier 1: `step_lines(text) >= 3`;
   - tier 2: `word_count(text) >= 80`;
   - tier 3: the rest.

   - `step_lines` counts numbered step lines only, matching `^\s*(?:\d+[.)]|#\.)\s+\S`.
     Bullets are not counted, because bullet lists in these docs are mostly reference
     entries (assistant's call, from the review).
   - Each tier is shuffled with `_rng(seed, f"{slot.category}|{slot.version_line}")`, and
     the tiers are joined in order. The anchor is `order[rank % len(order)]`, through
     `tier_of(text) -> int`.
   - So procedures come first, and an anchor repeats only after the whole pool is used.
     Rotating within tier 1 alone would repeat the 0 to 3 procedures that project setup,
     files and exploration have, against 6 to 8 slots each in a 70-slot batch
     (assistant's call, while implementing).
   - No Bonsai section within the budget raises the same `SamplerError` message as the
     random selector.
3. **Companion.** At most one more Bonsai section (MAX_BONSAI − 1). It comes from the same
   page (`path`) as the anchor and must fit the budget. The nearest by `ordinal` wins,
   lower ordinal on a tie. With no candidate on that page, there is no companion.
4. **Manual.** At most one Manual section: the highest `bm25_scores` against the query
   anchor title + anchor text, among Manual records that fit the remaining budget. It is
   offered only if its score is above 0, and a tie goes to the lower `id`.
5. **Order.** Anchor, companion, then Manual. Each becomes a `CitedSection(id,
   page_sha256, source, pin_id)`.

- [ ] **Step 1: Write the failing tests** (fixtures as `tests/test_sampler.py` builds them:
  committed `config/doc-sources.json`, `reference/setup-profiles.json`,
  `tests/fixtures/docs`)

```python
def test_same_seed_same_sections():           # two calls, equal lists
def test_anchors_go_through_the_tiers_in_order():
    # 70 development slots: per (category, version line), anchor tiers are sorted, and
    # the tier-1 anchors number min(slots, tier-1 pool size)
def test_anchors_do_not_repeat_within_a_batch():
def test_distinct_offered_sets():             # 70 slots, 70 distinct sets; print the count
def test_companion_is_on_the_anchor_page():   # 2nd Bonsai section, if any, shares path
def test_budget_holds_on_the_slice():         # sum of word_count <= 1200, all 70 slots
def test_composition_limits():               # <= 2 Bonsai, <= 1 Manual, Bonsai first
def test_no_manual_pool_gives_bonsai_only():
    # a VL-older slot in bonsai_modeling: no blender-manual-4-5 section offered, no raise
# Constructed pools (monkeypatch retrieval's pool builder), so each branch really runs:
def test_falls_back_to_tier_2():              # no record with step_lines >= 3
def test_falls_back_to_tier_3():              # no step lines and every record < 80 words
def test_budget_holds_with_a_long_anchor():   # an 1,100-word anchor: no companion, no Manual
def test_manual_needs_term_overlap():         # Manual records sharing no term: none offered
def test_no_bonsai_within_budget_raises():    # SamplerError, same message as sampler
def test_sections_match_category_and_version_line():   # parametrize as in test_sampler
def test_offered_ids_render():                # sampler.section_texts(offered, FIXTURES) works
def test_random_selector_draw_unchanged():
    # select_sections("random-v1", slot, 7, ...) == sampler.sample_sections(slot, 7, ...)
    # for the pinned slot of test_draw_is_pinned_for_a_fixed_seed_and_slot
def test_task_draw_is_pinned_for_a_fixed_seed_and_slot():
    # slot ("bonsai_modeling-001", "bonsai_modeling", "SP-01", "VL-current"), seed 7:
    # pin the ids printed on first green run; re-pin only with a dated entry
def test_step_lines_counts_numbered_lines_only():
    assert step_lines("1. Select\n2) Add\n#. Save\n- tip\n* other\nplain") == 3
```

- [ ] **Step 2:** Run `uv run --locked pytest tests/test_retrieval.py -q`. Expected: FAIL
  (no module).
- [ ] **Step 3:** Implement `retrieval.py` with the rule above. Build the pool in one
  private function, `_pool(slot, config, profiles, fixtures_dir) -> tuple[list[dict], list[dict]]`
  (Bonsai records, Manual records), so the tests can monkeypatch it. `fixture_sections`
  re-reads the pages, so call it once per call, not once per source.
- [ ] **Step 4:** Run the same command. Expected: PASS. Fill in the pinned ids in
  `test_task_draw_is_pinned…` from the first green run, then rerun. Also run
  `uv run --locked pytest tests/test_sampler.py tests/test_gate_freeze.py -q`. Expected:
  PASS, unchanged.
- [ ] **Step 5:** Commit `src/bonsai_help/retrieval.py tests/test_retrieval.py` with the
  message "Add the task-matched section selector".

### Task 3: Generation uses the configured selector

**Files:**
- Modify: `src/bonsai_help/generate.py` (`_plan`, about lines 165-181)
- Modify: `src/bonsai_help/judge.py` (`FROZEN_JUDGE_MODULES`, about line 169: add
  `"retrieval"`)
- Modify: `src/bonsai_help/collection_report.py` (`SETTINGS`: add `"selector"`)
- Test: `tests/test_generation.py`, `tests/test_judge.py` and `tests/test_collection_report.py`

**Interfaces:**
- Consumes: `retrieval.select_sections` and `RunConfig.selector`.
- Produces: the `offered_sections` of each start and item come from the configured
  selector. The run manifest's `settings` record `selector`, through `public_settings`.
  `collection_report.SETTINGS` gains `"selector"`, read with `.get` so older collections
  show `None`.

- [ ] **Step 1: Write the failing tests**

```python
def test_plan_uses_task_selector(tmp_path):
    # fake client run, count 5, selector "task-v1": each item's offered_sections ==
    # retrieval.select_task_sections(slot, config.seed, ...)
def test_plan_default_selector_is_unchanged(tmp_path):
    # selector omitted: offered_sections == sampler.sample_sections(...) for each slot
def test_manifest_records_the_selector(tmp_path):
    # manifest["settings"]["selector"] == "task-v1"
def test_resume_refuses_a_changed_selector(tmp_path):
    # run with random-v1 interrupted, resume with task-v1 -> refused, nothing written
```

  - In `tests/test_judge.py::test_frozen_judge_identity_covers_the_render_path`, add
    `"retrieval"` to the asserted frozen subset.
  - In `tests/test_collection_report.py`, add `test_report_shows_the_selector`: the
    report's settings carry `selector`, and `None` for a collection made before it.
- [ ] **Step 2:** Run `uv run --locked pytest tests/test_generation.py tests/test_judge.py tests/test_collection_report.py -k "selector or frozen_judge_identity" -q`
  (one `-k`: pytest keeps only the last). Expected: FAIL for
  `test_plan_uses_task_selector`, `test_frozen_judge_identity_covers_the_render_path` and
  `test_report_shows_the_selector`. The other three already pass after Task 1 and stay as
  regression guards.
- [ ] **Step 3:** In `_plan`, compute `ranks = plan_ranks(slots)`, and replace the
  `sample_sections(...)` call with
  `select_sections(config.selector, slot, config.seed, rank=rank, config=doc_config, profiles=profiles, fixtures_dir=fixtures_dir)`.
  Add `"retrieval"` to `FROZEN_JUDGE_MODULES`, with a comment citing Task 0's entry, and
  add `"selector"` to `collection_report.SETTINGS`.
- [ ] **Step 4:** Run the same command. Expected: PASS. Then run the full suite on a
  machine with no local model running: the four commands under Verification in
  `AGENTS.md`. Expected: all pass, `test_gate_freeze` included.
- [ ] **Step 5:** Commit `src/bonsai_help/generate.py src/bonsai_help/judge.py src/bonsai_help/collection_report.py tests/test_generation.py tests/test_judge.py tests/test_collection_report.py`
  with the message "Plan each slot with the configured section selector". In the commit
  body, note that `--frozen-judge b8-judge-v2` now refuses until decision C is carried out.

### Task 4: Sync the rules text (docs only)

**Files:**
- Modify: `AGENTS.md` (the Phase B line at about 124, the prompts and gate-freeze lines
  at about 157-160, and "B8 changes no module in `judge.FROZEN_JUDGE_MODULES`" at about
  222), `README.md` (the generation section, and lines 541-544),
  `docs/MP1-BONSAI-HELP-CHATBOT.md` (§7 Step 1.1 and Step 6 lines 167, 170 and 197). Plan
  text changes only on Chad's direction, which Task 0 records.

- [ ] **Step 1:** In each file, state that the corrected pipeline uses `task-v1` section
  selection (and the Stage-2 model, if one is adopted). Phase B's prompt change is measured
  against a baseline built with the same selector and model (decision B). Original
  criteria are unchanged. Cite Task 0's entry. Add a README paragraph on
  `selector` (`random-v1` | `task-v1`) and the rule from Task 2.
- [ ] **Step 2:** Show Chad the diff. Commit on his word with the message "Sync the rules
  text with the retrieval amendment".

## Stage 1: a local diagnostic of `task-v1` (runs, no new code)

This runs before any hosted run, because it is free and isolates the selector's effect on
one fixed model. It is diagnostic only.

0. First, `development-v5-f` (the narrowed C6 candidate) is graded and logged under the
   keep rule. The "last kept prompt" below is v5 if C6-narrow is kept, else v4, and its run
   is the paired reference.
1. Make a git-ignored config: a copy of the last kept prompt's development config with
   `"selector": "task-v1"`, seed 2027 and the development split.
2. Run two runs on the 30 test slots (`generate --count 30`, then `gate`), with new run ids.
   This is under the standing development go-ahead. The two runs give the noise band.
3. Grade them blind with the stand-in grader, the same instrument as today, paired by slot
   with the reference run. The keep rule, with target D1:
   - D1 failures at least 4 below the reference in both runs (beyond the noise band of 3);
   - overall pass not lower;
   - no other dimension more than 3 worse.
   Report gate retention, near-duplicate drops and distinct offered sets beside it.
4. Log both runs, per-slot D1 on the 10 hard slots, and the decision in
   `docs/DECISIONS.md`, with an iteration-log row.

## Stage 2: the hosted generator and judge (a separate plan)

Chad chose "GPT generator, Opus judge (Recommended)". The hosted-path plan is written
next and needs his approval before anything hosted runs. It covers:
- the exact model ids;
- an enforced cost cap, and keys from environment variables;
- a provider model id recorded where a model file hash is required today;
- a judge prompt with no human ratings;
- Phase A for the new judge on the existing frozen labels;
- prompt engineering on the strong generator with `task-v1`.

Any development collection, cohort or labeled assessment built for it needs Chad's
explicit go-ahead, beyond the standing development go-ahead.

## Stage 3: the assessed comparison (a separate pre-registration, later)

This is written as its own dated pre-registration when Stage 2 is settled. It follows the
B8 and v2 precedents:
- arm configs that differ by the prompt only (decision B1), with the same generator,
  selector, temperature and embedding model;
- new collection, cohort and assessment ids and seeds;
- at least 20 blind labels per arm;
- outcomes and stop rule as in B8;
- `retrieval.py` added to a dated freeze, mirroring the gate freeze, before any assessed
  collection.

Every collection, labeled round and judge run in it needs Chad's explicit go-ahead.

## Review fixes (November 28, 2026)

The independent review (code feasibility and rules) found the following, all applied
above:
- the tier-1 test counted bullets, so its fallback was never reached;
- anchors could pile onto one section;
- `pytest -k` was given twice;
- the selector was missing from the collection report;
- superseded owner choices were not named;
- the in-flight `development-v5-f` run was not covered;
- the 16-of-20 trigger was below the strict ratio;
- C1 had no tooling (now superseded by the hosted judge).
