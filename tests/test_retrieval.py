"""The task-matched section selector (`task-v1`) and the selector dispatch."""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

import pytest

from bonsai_help import docs_index, retrieval, sampler
from bonsai_help.doc_sources import CATEGORIES, load_config
from bonsai_help.setup import SetupProfiles

ROOT = Path(__file__).resolve().parents[1]
CONFIG = load_config(ROOT / "config/doc-sources.json")
PROFILES = SetupProfiles.model_validate(
    json.loads((ROOT / "reference/setup-profiles.json").read_bytes())
)
FIXTURES = ROOT / "tests/fixtures/docs"
LINES = {line.id: line for line in PROFILES.version_lines}
RECORDS = {r["id"]: r for r in sampler.fixture_sections(CONFIG, FIXTURES)}


def slot(category="bonsai_modeling", n=1, line="VL-current"):
    profile = next(p for p in PROFILES.profiles if p.version_line == line)
    return sampler.Slot(f"{category}-{n:03d}", category, profile.id, line)


def offer(a_slot, seed=7, rank=0):
    return retrieval.select_task_sections(
        a_slot, seed, rank=rank, config=CONFIG, profiles=PROFILES, fixtures_dir=FIXTURES
    )


def planned(split="development", count=70, seed=2027):
    slots = sampler.plan_slots(PROFILES, split, count)
    ranks = retrieval.plan_ranks(slots)
    return [(s, offer(s, seed, r)) for s, r in zip(slots, ranks, strict=True)]


@pytest.fixture(scope="module")
def plan():
    return planned()


def words(sections):
    return sum(docs_index.word_count(RECORDS[s.id]["text"]) for s in sections)


def test_step_lines_counts_numbered_lines_only():
    assert retrieval.step_lines("1. Select\n2) Add\n#. Save\n- tip\n* other\nplain") == 3
    assert retrieval.step_lines("") == 0


def test_plan_ranks_count_earlier_slots_of_the_same_category_and_line():
    a, b = slot("bonsai_modeling", 1), slot("bonsai_modeling", 2)
    c, d = slot("bonsai_modeling", 3, "VL-older"), slot("model_exploration", 4)
    assert retrieval.plan_ranks([a, b, c, d, a]) == [0, 1, 0, 0, 2]


def test_same_seed_same_sections():
    assert offer(slot()) == offer(slot())
    assert offer(slot(), rank=1) == offer(slot(), rank=1)


def test_composition_limits_and_order(plan):
    for a_slot, sections in plan:
        sources = [s.source for s in sections]
        line = LINES[a_slot.version_line].sources
        assert 1 <= sources.count(line.bonsai_docs) <= sampler.MAX_BONSAI
        assert sources.count(line.blender_manual) <= sampler.MAX_MANUAL
        assert set(sources) <= {line.bonsai_docs, line.blender_manual}
        assert sources[0] == line.bonsai_docs
        assert sorted(sources, key=lambda s: s != line.bonsai_docs) == sources


def test_budget_holds_on_the_slice(plan):
    for _, sections in plan:
        assert words(sections) <= sampler.WORD_BUDGET


@pytest.mark.parametrize("category", CATEGORIES)
@pytest.mark.parametrize("line", ["VL-current", "VL-older"])
def test_sections_match_category_and_version_line(category, line):
    for n in range(1, 8):
        for section in offer(slot(category, n, line), rank=n - 1):
            record = RECORDS[section.id]
            assert sampler._eligible(record, category)
            assert record["source"] in {
                LINES[line].sources.bonsai_docs,
                LINES[line].sources.blender_manual,
            }
            assert (section.page_sha256, section.pin_id) == (
                record["page_sha256"],
                record["pin_id"],
            )


def by_group(plan):
    groups = defaultdict(list)
    for a_slot, sections in plan:
        groups[(a_slot.category, a_slot.version_line)].append(RECORDS[sections[0].id])
    return groups


def test_anchors_go_through_the_tiers_in_order(plan):
    for (category, line), anchors in by_group(plan).items():
        bonsai, _ = retrieval._pool(slot(category, 1, line), CONFIG, PROFILES, FIXTURES)
        counts = [sum(retrieval.tier_of(r["text"]) == t for r in bonsai) for t in (1, 2, 3)]
        tiers = [retrieval.tier_of(r["text"]) for r in anchors]
        assert tiers == sorted(tiers), (category, line)
        assert tiers.count(1) == min(len(anchors), counts[0]), (category, line)


def test_anchors_do_not_repeat_within_a_batch(plan):
    for key, anchors in by_group(plan).items():
        ids = [r["id"] for r in anchors]
        assert len(set(ids)) == len(ids), key


def test_distinct_offered_sets(plan):
    sets = {frozenset(s.id for s in sections) for _, sections in plan}
    assert len(sets) == len(plan)
    bonsai = {
        frozenset(s.id for s in sections if s.source.startswith("bonsai-docs"))
        for _, sections in plan
    }
    assert len(bonsai) >= len(plan) - 2
    procedures = sum(retrieval.tier_of(RECORDS[s[0].id]["text"]) == 1 for _, s in plan)
    print(
        f"70 development slots, seed 2027: {len(sets)} distinct sets, {procedures} procedure anchors"
    )


def test_companion_is_on_the_anchor_page(plan):
    pairs = 0
    for a_slot, sections in plan:
        source = LINES[a_slot.version_line].sources.bonsai_docs
        bonsai = [s for s in sections if s.source == source]
        if len(bonsai) == 2:
            pairs += 1
            assert RECORDS[bonsai[0].id]["path"] == RECORDS[bonsai[1].id]["path"]
    assert pairs >= 10


def test_no_manual_pool_gives_bonsai_only():
    a_slot = slot("bonsai_modeling", 1, "VL-older")
    assert retrieval._pool(a_slot, CONFIG, PROFILES, FIXTURES)[1] == []
    sections = offer(a_slot)
    assert sections
    assert all(s.source == LINES["VL-older"].sources.bonsai_docs for s in sections)


def test_offered_ids_render(plan):
    for _, sections in plan[:10]:
        texts = sampler.section_texts(sections, FIXTURES)
        assert list(texts) == [s.id for s in sections]
        assert all(t.strip() for t in texts.values())


def test_random_selector_draw_unchanged():
    pinned = sampler.Slot("bonsai_modeling-001", "bonsai_modeling", "SP-01", "VL-current")
    via = retrieval.select_sections(
        "random-v1", pinned, 7, rank=3, config=CONFIG, profiles=PROFILES, fixtures_dir=FIXTURES
    )
    direct = sampler.sample_sections(
        pinned, 7, config=CONFIG, profiles=PROFILES, fixtures_dir=FIXTURES
    )
    assert via == direct


def test_unknown_selector_is_a_clear_error():
    with pytest.raises(sampler.SamplerError, match="unknown section selector"):
        retrieval.select_sections(
            "bm25", slot(), 7, rank=0, config=CONFIG, profiles=PROFILES, fixtures_dir=FIXTURES
        )


def test_task_draw_is_pinned_for_a_fixed_seed_and_slot():
    pinned = sampler.Slot("bonsai_modeling-001", "bonsai_modeling", "SP-01", "VL-current")
    ids = [s.id for s in offer(pinned, 7, 0)]
    assert ids == PINNED_TASK_DRAW


# Constructed pools: monkeypatch `_pool`, so each fallback branch really runs.


def record(rid, text, *, source="bonsai-docs", path="a.rst", ordinal=0, title="T"):
    return {
        "id": f"{source}:{path}#L{ordinal + 1}-L{ordinal + 2}",
        "source": source,
        "path": path,
        "ordinal": ordinal,
        "title": title,
        "text": text,
        "page_sha256": "0" * 64,
        "pin_id": f"{source}-pin",
        "_name": rid,
    }


def with_pool(monkeypatch, bonsai, manual=()):
    monkeypatch.setattr(retrieval, "_pool", lambda *a: (list(bonsai), list(manual)))


def names(sections, pool):
    by_id = {r["id"]: r["_name"] for r in pool}
    return [by_id[s.id] for s in sections]


def test_falls_back_to_tier_2(monkeypatch):
    long_ref = record("long", "word " * 90, ordinal=0)
    short = record("short", "a few words here only", ordinal=5, path="b.rst")
    with_pool(monkeypatch, [long_ref, short])
    anchors = [names(offer(slot(), rank=r), [long_ref, short])[0] for r in range(3)]
    assert anchors == ["long", "short", "long"]


def test_falls_back_to_tier_3(monkeypatch):
    a = record("a", "short text one here", ordinal=0, path="a.rst")
    b = record("b", "short text two here", ordinal=0, path="b.rst")
    with_pool(monkeypatch, [a, b])
    anchors = {names(offer(slot(), rank=r), [a, b])[0] for r in range(2)}
    assert anchors == {"a", "b"}


def test_numbered_procedure_beats_a_longer_reference(monkeypatch):
    proc = record("proc", "1. Select\n2. Add\n3. Save", ordinal=0, path="p.rst")
    ref = record("ref", "word " * 300, ordinal=0, path="r.rst")
    with_pool(monkeypatch, [proc, ref])
    assert names(offer(slot()), [proc, ref]) == ["proc"]
    assert names(offer(slot(), rank=1), [proc, ref]) == ["ref"]


def test_budget_holds_with_a_long_anchor(monkeypatch):
    anchor = record("anchor", "1. step\n2. step\n3. step\n" + "door " * 1100, ordinal=1)
    sibling = record("sibling", "door " * 150, ordinal=2)
    manual = record("manual", "door " * 150, source="blender-manual", path="m.rst")
    with_pool(monkeypatch, [anchor, sibling], [manual])
    assert names(offer(slot()), [anchor, sibling, manual]) == ["anchor"]


def test_companion_is_the_nearest_on_the_page(monkeypatch):
    anchor = record("anchor", "1. a\n2. b\n3. c", ordinal=4)
    far = record("far", "text far away here", ordinal=9)
    before = record("before", "text just before here", ordinal=3)
    after = record("after", "text just after here", ordinal=5)
    other = record("other", "text on another page", ordinal=4, path="z.rst")
    pool = [anchor, far, before, after, other]
    with_pool(monkeypatch, pool)
    assert names(offer(slot()), pool) == ["anchor", "before"]


def test_manual_needs_term_overlap(monkeypatch):
    anchor = record("anchor", "1. Select the wall\n2. Add a door\n3. Regenerate")
    unrelated = record("unrelated", "zzz qqq xxx yyy", source="blender-manual", path="m.rst")
    with_pool(monkeypatch, [anchor], [unrelated])
    assert names(offer(slot()), [anchor, unrelated]) == ["anchor"]


def test_manual_is_the_best_match(monkeypatch):
    anchor = record("anchor", "1. Select the wall\n2. Add a door\n3. Regenerate the wall")
    weak = record("weak", "select objects in the viewport", source="blender-manual", path="m1.rst")
    strong = record(
        "strong",
        "regenerate the wall after a door is added",
        source="blender-manual",
        path="m2.rst",
    )
    pool = [anchor, weak, strong]
    with_pool(monkeypatch, [anchor], [weak, strong])
    assert names(offer(slot()), pool) == ["anchor", "strong"]


def test_no_bonsai_within_budget_raises(monkeypatch):
    expected = (
        "bonsai_modeling-001: no eligible bonsai-docs section for bonsai_modeling within 1200 words"
    )
    with_pool(monkeypatch, [record("huge", "word " * 1300)])
    with pytest.raises(sampler.SamplerError) as caught:
        offer(slot())
    assert str(caught.value) == expected
    with_pool(monkeypatch, [])
    with pytest.raises(sampler.SamplerError) as caught:
        offer(slot())
    assert str(caught.value) == expected


def test_manual_tie_goes_to_the_lower_id(monkeypatch):
    anchor = record("anchor", "1. Select the wall\n2. Add a door\n3. Regenerate the wall")
    first = record("first", "regenerate the wall", source="blender-manual", path="a.rst")
    second = record("second", "regenerate the wall", source="blender-manual", path="b.rst")
    with_pool(monkeypatch, [anchor], [first, second])
    assert names(offer(slot()), [anchor, first, second]) == ["anchor", "first"]


# Pinned November 28, 2026 (first green run); re-pin only with a dated DECISIONS entry.
PINNED_TASK_DRAW = [
    "bonsai-docs:src/bonsai/docs/guides/authoring/basic_modeling/creating_walls.rst#L11-L20",
    "bonsai-docs:src/bonsai/docs/guides/authoring/basic_modeling/creating_walls.rst#L1-L10",
    "blender-manual:manual/scene_layout/object/properties/transforms.rst#L1-L91",
]
