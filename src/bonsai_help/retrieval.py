"""Section selectors: which pinned documentation sections a generation slot is offered.

`random-v1` is the seeded random draw of `sampler.sample_sections`, unchanged. `task-v1`
(the retrieval amendment, Chad, November 28, 2026, in `docs/DECISIONS.md`) builds the offer
around one task:

1. Pool: the sections eligible for the slot's category (`sampler._eligible`) from the slot's
   version line, its Bonsai docs source and its Manual source, sorted by id.
2. Anchor: one Bonsai section within the word budget. The sections fall in three tiers:
   (1) at least 3 numbered step lines, (2) at least 80 words, (3) the rest. Each tier is
   shuffled once per category and version line, and the tiers are joined in that order.
   The anchor is the slot's `rank` into the joined order. So procedures come first, and an
   anchor repeats only after every eligible section of the pool has been used: a category
   with few procedures moves on to its longest reference sections, rather than offering
   the same set again to the near-duplicate gate.
3. Companion: at most one more Bonsai section, from the anchor's page, the nearest by
   ordinal (lower on a tie), within the budget.
4. Manual: at most one Manual section, the best BM25 match for the anchor's title and text
   among those within the remaining budget, offered only with a score above 0 (lower id on
   a tie).

The limits are the random selector's: `MAX_BONSAI`, `MAX_MANUAL` and `WORD_BUDGET`. The
selection is deterministic in the seed, the slot, its rank and the pool, with no model or
embedding call. Section ids and `CitedSection` records are the same as the random draw's,
so every later stage reads them through `sampler.section_texts` unchanged.
"""

from __future__ import annotations

import re
from collections.abc import Sequence
from pathlib import Path

from bonsai_help.doc_sources import DocSources
from bonsai_help.docs_index import bm25_scores, word_count
from bonsai_help.sampler import (
    MAX_BONSAI,
    MAX_MANUAL,
    WORD_BUDGET,
    SamplerError,
    Slot,
    _eligible,
    _rng,
    fixture_sections,
    sample_sections,
)
from bonsai_help.schemas import CitedSection
from bonsai_help.setup import SetupProfiles

SELECTORS = ("random-v1", "task-v1")
MIN_STEP_LINES = 3
MIN_TIER_2_WORDS = 80
# Numbered steps only ("1.", "2)", "#."); bullet lists in these docs are mostly reference
# entries, so they do not mark a procedure (assistant's call, from the plan review).
_STEP = re.compile(r"^\s*(?:\d+[.)]|#\.)\s+\S")


def step_lines(text: str) -> int:
    """The number of numbered step lines in a section's text."""
    return sum(1 for line in text.split("\n") if _STEP.match(line))


def tier_of(text: str) -> int:
    """1 for a numbered procedure, 2 for a longer section, 3 for the rest."""
    if step_lines(text) >= MIN_STEP_LINES:
        return 1
    return 2 if word_count(text) >= MIN_TIER_2_WORDS else 3


def plan_ranks(slots: Sequence[Slot]) -> list[int]:
    """Each slot's rank: how many earlier slots share its category and version line."""
    seen: dict[tuple[str, str], int] = {}
    ranks = []
    for slot in slots:
        key = (slot.category, slot.version_line)
        ranks.append(seen.get(key, 0))
        seen[key] = ranks[-1] + 1
    return ranks


def _pool(
    slot: Slot, config: DocSources, profiles: SetupProfiles, fixtures_dir: Path
) -> tuple[list[dict], list[dict]]:
    """The slot's eligible Bonsai and Manual records, each sorted by id."""
    line = next((v for v in profiles.version_lines if v.id == slot.version_line), None)
    if line is None:
        raise SamplerError(f"{slot.slot_id}: unknown version line {slot.version_line!r}")
    records = sorted(
        (r for r in fixture_sections(config, fixtures_dir) if _eligible(r, slot.category)),
        key=lambda r: r["id"],
    )
    bonsai = [r for r in records if r["source"] == line.sources.bonsai_docs]
    manual = [r for r in records if r["source"] == line.sources.blender_manual]
    return bonsai, manual


def _bonsai_source(slot: Slot, profiles: SetupProfiles) -> str:
    line = next((v for v in profiles.version_lines if v.id == slot.version_line), None)
    return line.sources.bonsai_docs if line is not None else "Bonsai docs"


def _anchor(slot: Slot, seed: int, rank: int, bonsai: list[dict], source: str) -> dict:
    fitting = [r for r in bonsai if word_count(r["text"]) <= WORD_BUDGET]
    if not fitting:
        raise SamplerError(
            f"{slot.slot_id}: no eligible {source} section for {slot.category} "
            f"within {WORD_BUDGET} words"
        )
    rng = _rng(seed, f"{slot.category}|{slot.version_line}")
    order: list[dict] = []
    for tier in (1, 2, 3):
        members = [r for r in fitting if tier_of(r["text"]) == tier]
        rng.shuffle(members)
        order += members
    return order[rank % len(order)]


def select_task_sections(
    slot: Slot,
    seed: int,
    *,
    rank: int,
    config: DocSources,
    profiles: SetupProfiles,
    fixtures_dir: Path,
) -> list[CitedSection]:
    """The `task-v1` offer: anchor, at most one same-page companion, at most one Manual."""
    bonsai, manual = _pool(slot, config, profiles, fixtures_dir)
    anchor = _anchor(slot, seed, rank, bonsai, _bonsai_source(slot, profiles))
    chosen = [anchor]
    words = word_count(anchor["text"])
    if MAX_BONSAI > 1:
        companions = [
            r
            for r in bonsai
            if r["id"] != anchor["id"]
            and r["path"] == anchor["path"]
            and words + word_count(r["text"]) <= WORD_BUDGET
        ]
        if companions:
            near = min(
                companions,
                key=lambda r: (abs(r["ordinal"] - anchor["ordinal"]), r["ordinal"]),
            )
            chosen.append(near)
            words += word_count(near["text"])
    if MAX_MANUAL:
        fitting = [r for r in manual if words + word_count(r["text"]) <= WORD_BUDGET]
        if fitting:
            query = f"{anchor['title'] or ''}\n{anchor['text']}"
            scores = bm25_scores([r["text"] for r in fitting], query)
            best = max(range(len(fitting)), key=lambda i: (scores[i], -i))
            if scores[best] > 0:
                chosen.append(fitting[best])
    return [
        CitedSection(
            id=r["id"], page_sha256=r["page_sha256"], source=r["source"], pin_id=r["pin_id"]
        )
        for r in chosen
    ]


def select_sections(
    selector: str,
    slot: Slot,
    seed: int,
    *,
    rank: int,
    config: DocSources,
    profiles: SetupProfiles,
    fixtures_dir: Path,
) -> list[CitedSection]:
    """The configured selector's offer for one slot; `random-v1` ignores `rank`."""
    if selector == "random-v1":
        return sample_sections(
            slot, seed, config=config, profiles=profiles, fixtures_dir=fixtures_dir
        )
    if selector == "task-v1":
        return select_task_sections(
            slot, seed, rank=rank, config=config, profiles=profiles, fixtures_dir=fixtures_dir
        )
    raise SamplerError(f"unknown section selector {selector!r}; expected one of {SELECTORS}")
