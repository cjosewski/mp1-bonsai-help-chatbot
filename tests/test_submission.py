"""B10 export: whitelisted records and the private-detail scan (synthetic records only)."""

from __future__ import annotations

import json

import pytest

from bonsai_help import submission
from bonsai_help.cli import main

ITEM = {
    "item_id": "c-b01-bonsai_modeling-001",
    "trace_id": "t-1",
    "attempt_id": "a-1",
    "parent_attempt_id": None,
    "run_id": "c-b01",
    "category": "bonsai_modeling",
    "setup_id": "SP-01",
    "version_line": "VL-current",
    "slot_id": "bonsai_modeling-001",
    "prompt_variant": "corrected",
    "prompt_hash": "p" * 64,
    "sampler_seed": 7,
    "generated_at": "2026-11-29T00:00:00+00:00",
    "model": "synthetic-private-model-id",
    "model_sha256": "m" * 64,
    "cited_sections": [{"id": "bonsai-docs:x.rst#L1-L2", "page_sha256": "s" * 64}],
    "offered_sections": [{"id": "bonsai-docs:y.rst#L1-L2"}],
    "quotes": [{"section_id": "bonsai-docs:x.rst#L1-L2", "text": "synthetic quote words here"}],
    "item": {
        "question": "q",
        "answer": "a",
        "equipment_problem": "e",
        "tools_required": ["t"],
        "steps": ["1", "2", "3"],
        "safety_info": "s",
        "tips": ["tip"],
        "problem": "legacy field never exported",
    },
}


def test_dataset_and_trace_records_carry_no_model_identity():
    record = submission.dataset_record(ITEM)
    assert list(record["payload"]) == list(submission.PAYLOAD)
    assert record["cited_section_ids"] == ["bonsai-docs:x.rst#L1-L2"]
    text = json.dumps([record, submission.trace_record(ITEM)])
    for private in ("synthetic-private-model-id", "m" * 64, "offered_sections", "legacy field"):
        assert private not in text


def test_gate_record_drops_the_endpoint():
    report = {"run_id": "r", "embedding_model": "e", "embedding_base_url": "http://h:1/v1"}
    record = submission.gate_record(report)
    assert record["embedding_model"] == "e"
    assert "embedding_base_url" not in record


def test_judge_records_keep_decisions_and_reasons_only(tmp_path):
    path = tmp_path / "assessments" / "a" / "judges" / "j" / "attempts.jsonl"
    path.parent.mkdir(parents=True)
    completed = {
        "event": "attempt_completed",
        "blind_id": "L-001",
        "attempt_id": "j:L-001:1",
        "attempt_number": 1,
        "parent_attempt_id": None,
        "valid": True,
        "completed_at": "2026-11-29T00:00:00+00:00",
        "input": [{"role": "system", "content": "judge prompt"}],
        "response_model": "synthetic-judge-id",
        "raw_response": "raw",
        "judgment": {"D1": {"decision": 1, "reason": "ok"}},
    }
    started = {"event": "attempt_started", "blind_id": "L-001"}
    path.write_text(json.dumps(started) + "\n" + json.dumps(completed) + "\n", encoding="utf-8")
    records = submission.judge_records(tmp_path, "a", "j")
    assert len(records) == 1
    assert records[0]["judgment"] == {"D1": {"decision": 1, "reason": "ok"}}
    text = json.dumps(records)
    for private in ("judge prompt", "synthetic-judge-id", "raw"):
        assert private not in text


@pytest.mark.parametrize(
    "line",
    [
        "/home/someone/models/x",
        "/Users/someone/Library",
        "/mnt/share/.env",
        "http://192.168.1.20:8080/v1",
        "localhost:8081",
        "server.key",
        "model.Q8_0.gguf",
        "OPENROUTER_API_KEY",
    ],
)
def test_scan_flags_private_details(tmp_path, line):
    (tmp_path / "a.jsonl").write_text(json.dumps({"x": line}) + "\n", encoding="utf-8")
    assert submission.scan(tmp_path)


def test_scan_allows_doc_placeholders_and_versions(tmp_path):
    text = "Open /Users/{YOUR_USER}/Library in Blender 5.2 with Bonsai 0.9.0, IFC4X3."
    (tmp_path / "a.jsonl").write_text(json.dumps({"x": text}) + "\n", encoding="utf-8")
    assert submission.scan(tmp_path) == []


def test_the_export_is_written_once(tmp_path, capsys):
    target = tmp_path / "submission"
    target.mkdir()
    (target / submission.MANIFEST).write_text("{}", encoding="utf-8")
    spec = tmp_path / "spec.json"
    spec.write_text('{"comparisons": []}', encoding="utf-8")
    with pytest.raises(submission.SubmissionError, match="written once"):
        submission.export_submission(tmp_path, spec, target)
    args = ["export-submission", "--spec", str(spec), "--target", str(target)]
    assert main([*args, "--artifact-root", str(tmp_path)]) == 1
    assert "written once" in capsys.readouterr().err


def _replay_target(tmp_path):
    from bonsai_help.analysis import arm_figures
    from bonsai_help.evaluation_schemas import DIMENSIONS

    def label(arm, ok):
        return {
            "arm": arm,
            "category": "bonsai_modeling",
            "decisions": dict.fromkeys(DIMENSIONS, ok),
        }

    labels = [label("baseline", 0)] * 4 + [label("corrected", 1)] * 3 + [label("corrected", 0)]
    target = tmp_path / "submission"
    (target / "labels").mkdir(parents=True)
    (target / "charts" / "x").mkdir(parents=True)
    (target / "labels" / "x.jsonl").write_text(
        "".join(json.dumps(r) + "\n" for r in labels), encoding="utf-8"
    )
    (target / "charts" / "x" / "data.json").write_text(
        json.dumps({"figures": arm_figures(labels)}), encoding="utf-8"
    )
    files = {
        name: __import__("hashlib").sha256((target / name).read_bytes()).hexdigest()
        for name in ("labels/x.jsonl", "charts/x/data.json")
    }
    spec = {"comparisons": [{"name": "x", "assessment_id": "a"}]}
    (target / submission.MANIFEST).write_text(
        json.dumps({"spec": spec, "files": files}), encoding="utf-8"
    )
    return target


def test_replay_recomputes_the_exported_figures(tmp_path):
    (result,) = submission.replay(_replay_target(tmp_path))
    assert result["corrected_pass"]["count"] == 3
    assert result["improvement_ratio"] == pytest.approx(0.75)
    assert result["targets"]["improvement_ratio_met"] is False


def test_replay_refuses_a_changed_file(tmp_path):
    target = _replay_target(tmp_path)
    path = target / "labels" / "x.jsonl"
    path.write_text(path.read_text("utf-8").replace('"D1": 0', '"D1": 1', 1), encoding="utf-8")
    with pytest.raises(submission.SubmissionError, match="differs from"):
        submission.replay(target)
