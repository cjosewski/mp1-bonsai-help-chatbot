# Iteration log

Every prompt change in MP1, in order. Each row is assembled from the dated record in
`docs/DECISIONS.md`, which holds the full hypothesis, the hashes, the intervals and the
reasoning. Nothing here is new evidence.

How to read the figures:

- **Assessed** rows are pre-registered comparisons on the assessed split, scored by
  Chad's blind labels: 20 items per arm, counts with exact 95% Clopper-Pearson intervals.
  Only these are course evidence. Their charts are in `submission/charts/`.
- **Development** rows are on the development split and are diagnostic only. Before
  November 28 they were scored by a stand-in grader (assistant subagents, 3 blind votes,
  30 items). From November 28, the Sol rounds were scored by Chad's labels on the same
  paired slots (15 to 20 items).
- The generator was a local Qwen model through v4, and GPT 5.6 Sol (hosted, cost-capped)
  from November 28. The selector was random until November 28, then `task-v1`.
- "Overall" counts items that pass all six dimensions. "D*n* *k*" means *k* failures on
  that dimension.
- Each row's full record, including its next step, is the dated entry in
  `docs/DECISIONS.md`.

## Generator prompt

| Date | Version and change | Hypothesis | Before | After | Decision | Split |
| --- | --- | --- | --- | --- | --- | --- |
| Nov 24 | v1: quote instruction and `quotes` key | Ungrounded answers show as failed quote checks | (nothing measured yet) | (no run) | Kept as v1 | — |
| Nov 24 | v1 → v1.1: answer at least 60 words | Stating the gate's 60-word minimum reduces `answer_length` drops without padding | v1: `answer_length` dropped 33/70 (47.1%) | v1.1: 3/70 (4.3%) | Kept; v1.1 is the baseline prompt (pre-baseline fix, not Phase B) | Baseline collection (gate figures) |
| Nov 26 | v1.1 → v1.2: state the setup and assumptions (Phase B, pre-registered) | Fewer D5 failures | Baseline: D5 20/20, overall pass 0/20 | D5 1/20, overall pass 3/20; D1 4 → 9 | D5 supported; D1 worse; ratio 0.15, targets not met | Assessed (`b8-blind-1`) |
| Nov 26–27 | v2: rewrite in the course's reference prompt shape | Fewer D1 and D2 failures | Fresh v1.1 baseline: D1 12, D2 11, D5 19; overall pass 0/20 | D1 9, D2 7, D5 7; overall pass 2/20 | D1 and D2 partly supported; ratio 0.10, targets not met | Assessed (`v2-blind-1`) |
| Nov 27 | C1: one task from one section (on v2) | Fewer D1 failures | Overall 3, 2; D1 14, 17 | Overall 1; D1 17; D6 13 | Dropped | Development |
| Nov 27 | C2: ask only what the section gives | Fewer D1 failures | As above | Overall 1; D1 13; D6 12 | Dropped | Development |
| Nov 27 | C3: fixed setup and "This assumes" sentences | Fewer D5 failures | D5 11, 9 | Overall 3; D5 3 | Kept as v3 | Development |
| Nov 27 | C4: read-only safety risk (on v3) | Fewer D2 failures | D2 19 | Overall 3; D2 22 | Not kept | Development |
| Nov 27 | Role "AEC Modeling Specialist" (on v3; Chad's change) | Better items | Overall 3, 3; D3 10, 10 | Overall 2; D3 5 | Kept as v4 (borderline) | Development |
| Nov 28 | R1: docs-only steps, polite gap reply (on v4) | Fewer D1, D3 failures | Overall 2; D3 5 | Overall 1; D3 11 | Dropped | Development |
| Nov 28 | Gap-rule trigger (on v4) | Fewer D1, D4 failures | D1 14; D4 8 | D1 13; D4 5; D5 2 → 5 | Dropped | Development |
| Nov 28 | C6: tips from an unused cited fact (on v4) | Fewer D6 failures | D6 5 | D6 15 | Dropped | Development |
| Nov 28 | R2: one worked example (on v4) | Better items overall | Overall 2; D1 14; D6 5 | Overall 6; D1 18; D6 10 | Dropped | Development |
| Nov 28 | C6 scope clause only (on v4) | Fewer D4 failures | D4 8; D6 5 | D4 7; D6 14 | Dropped | Development |
| Nov 28 | `task-v1` section selector (Qwen, v4) | Fewer D1 failures | D1 14 | D1 13, 15 | No effect for Qwen; kept under the amendment | Development |
| Nov 28 | Generator changed to GPT 5.6 Sol (v4, `task-v1`) | A stronger model is not capped by size | Qwen v3: 6/20 (other slots) | Sol: 10/20 overall | Sol adopted (Chad) | Development (labels) |
| Nov 28 | v5: tips checked against the whole item (Sol) | Fewer D6 failures | D6 4, 3 | D6 5 | Dropped | Development |
| Nov 28 | v5 tips rule, paired retest (Sol) | Fewer D6 failures | D6 5, 6 | D6 9 | Dropped (confirmed) | Development |
| Nov 28 | v6: coverage rule, paired retest (Sol) | Fewer D1 failures | D1 2, 2 | D1 1; net unchanged | Dropped | Development |
| Nov 29 | v7: `safety_info` non-risks rule (Sol) | Fewer D2 failures | v4, 18 paired slots: overall 9/18; D2 2 | Overall 12/18; D2 0 | Kept (Chad); overall gain within regeneration noise | Development (labels) |
| Nov 29 | v8: two or three tips of different kinds (Sol) | Fewer D6 failures | v7, 15 common slots: overall 10/15; D6 2 | Overall 7/15; D6 0; D5 1 → 3; D2 0 → 2 | Dropped by the keep rule (Chad) | Development (labels) |
| Nov 29 | v9: one task per question (Sol) | Fewer D1 failures from unanswered parts | v7, 14 common slots: overall 9/14; D1 2 | Overall 11/14; D1 1; D2 0 → 1; D3 0 → 1. On its own 16 slots: 13/16 (81.3%; 54.4–96.0%) | Kept as the final prompt (Chad); within regeneration noise; never run on the assessed split | Development (labels) |

## Judge prompt

| Date | Version and change | Before | After | Decision |
| --- | --- | --- | --- | --- |
| Nov 25 | Judge v1 (Llama 3.3 70B, local), Phase A on `b6-labels-1` | — | Met 1 of 6 dimensions at ≥80% agreement | Phase A not met |
| Nov 25 | Judge v2: rules and examples from development disagreements only | v1: 1 of 6 | Met D5 and D6 | Phase A not met; carried to B8 under Chad's option (c), disclosed |

## What the log shows

- Each targeted rule usually fixed the dimension it aimed at: D5 in v1.2 and C3, D2 in
  v7, D6 in v8. But an item passes only if all six dimensions pass, and a regenerated item
  can fail somewhere else. With v7 at 87–100% per dimension, the product is about 61%,
  close to the 10 of 15 observed. Reaching 80% overall needs about 96% on every dimension.
- On 15 to 20 slots, regenerating items with the same prompt moved the overall count by
  about 3. That is the size of the gains being tested, so most single-round decisions
  could not be separated from noise.
- Neither assessed comparison met the course targets: a corrected overall pass of at
  least 80% and an improvement ratio above 0.80. The judge did not reach Phase A.
