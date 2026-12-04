"""B9 analysis: figures from synthetic label rows (no model, no saved run)."""

from __future__ import annotations

from types import SimpleNamespace

import pytest

from bonsai_help import analysis
from bonsai_help.cli import main
from bonsai_help.evaluation_schemas import DIMENSIONS


def row(arm: str, category: str = "bonsai_modeling", fail: tuple[str, ...] = ()) -> dict:
    return {
        "blind_id": "L-000",
        "arm": arm,
        "category": category,
        "slot_id": f"{category}-001",
        "decisions": {d: 0 if d in fail else 1 for d in DIMENSIONS},
    }


def test_rate_is_undefined_for_an_empty_denominator():
    assert analysis.rate(0, 0) == {"count": 0, "n": 0, "rate": None, "interval": None}
    figure = analysis.rate(3, 20)
    assert figure["rate"] == 0.15
    low, high = figure["interval"]
    assert 0 < low < 0.15 < high < 1


def test_an_item_passes_overall_only_if_all_six_pass():
    rows = [row("corrected"), row("corrected", fail=("D6",)), row("corrected", fail=("D1", "D5"))]
    summary = analysis.summarize(rows)
    assert summary["overall_pass"]["count"] == 1
    assert summary["overall_pass"]["n"] == 3
    assert summary["failures"]["D6"]["count"] == 1
    assert summary["failures"]["D1"]["count"] == 1
    assert summary["failures"]["D2"]["count"] == 0


def test_improvement_ratio_and_targets():
    rows = [row("baseline", fail=("D5",)) for _ in range(20)]
    rows += [row("corrected") for _ in range(17)] + [row("corrected", fail=("D1",))] * 3
    figures = analysis.arm_figures(rows)
    assert figures["improvement_ratio"] == pytest.approx(0.85)
    assert figures["targets"]["improvement_ratio_met"] is True
    assert figures["targets"]["corrected_pass_met"] is True


def test_exactly_080_reduction_does_not_pass():
    rows = [row("baseline", fail=("D2",)) for _ in range(10)]
    rows += [row("corrected") for _ in range(8)] + [row("corrected", fail=("D2",))] * 2
    figures = analysis.arm_figures(rows)
    assert figures["improvement_ratio"] == pytest.approx(0.80)
    assert figures["targets"]["improvement_ratio_met"] is False
    assert figures["targets"]["corrected_pass_met"] is True


def test_improvement_ratio_is_undefined_when_the_baseline_never_fails():
    rows = [row("baseline")] * 5 + [row("corrected")] * 5
    assert analysis.arm_figures(rows)["improvement_ratio"] is None


def test_segments_count_each_category_separately():
    rows = [row("baseline", "model_exploration", ("D3",)), row("baseline", "bonsai_modeling")]
    rows += [row("corrected", "model_exploration")]
    segments = analysis.arm_figures(rows)["segments"]
    assert segments["baseline"]["model_exploration"]["failures"]["D3"]["count"] == 1
    assert segments["baseline"]["bonsai_modeling"]["failures"]["D3"]["count"] == 0
    assert segments["corrected"]["ifc_data_and_materials"]["overall_pass"]["n"] == 0


def test_a_single_arm_is_refused():
    with pytest.raises(analysis.AnalysisError, match="baseline and a corrected arm"):
        analysis.arm_figures([row("baseline"), row("baseline")])


def test_an_unresolved_decision_is_refused_never_a_pass(monkeypatch, tmp_path):
    made = SimpleNamespace(
        manifest={"sources": [{"cohort_id": "c"}], "display_order": ["L-001"]},
    )
    monkeypatch.setattr(analysis, "load_assessment", lambda *a, **k: made)
    monkeypatch.setattr(analysis, "load_config", lambda path: None)
    decisions = {d: 1 for d in DIMENSIONS} | {"D4": None}
    monkeypatch.setattr(
        analysis, "load_reference", lambda m: {"labels": {"L-001": {"decisions": decisions}}}
    )
    monkeypatch.setattr(
        analysis,
        "load_key",
        lambda root, a: {"L-001": {"source_index": 0, "item_id": "i", "arm": "baseline"}},
    )
    item = {"item_id": "i", "category": "bonsai_modeling", "slot_id": "s"}
    monkeypatch.setattr(analysis, "_source", lambda root, c: ({}, [item]))
    with pytest.raises(analysis.AnalysisError, match="unresolved"):
        analysis.item_rows(tmp_path, "a-1")


def test_an_existing_report_is_never_overwritten(tmp_path):
    (tmp_path / "reports" / "r-1").mkdir(parents=True)
    with pytest.raises(analysis.AnalysisError, match="already exists"):
        analysis.write_analysis(tmp_path, "a-1", "r-1")
    for bad in ("", "../x", ".hidden"):
        with pytest.raises(analysis.AnalysisError, match="invalid report id"):
            analysis.write_analysis(tmp_path, "a-1", bad)


def test_cli_rejects_a_malformed_trail_and_reports_errors(tmp_path, capsys):
    code = main(["analysis", "--assessment-id", "a", "--report-id", "r", "--trail", "nolabel"])
    assert code == 2
    assert "ASSESSMENT=LABEL" in capsys.readouterr().err
    (tmp_path / "reports" / "r").mkdir(parents=True)
    args = ["analysis", "--assessment-id", "a", "--report-id", "r"]
    code = main([*args, "--artifact-root", str(tmp_path)])
    assert code == 1
    assert "already exists" in capsys.readouterr().err
