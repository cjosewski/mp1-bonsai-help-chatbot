"""B10: export the curated course submission set into `submission/`, with a hash manifest.

`bonsai-help export-submission --spec config/submission.json` reads saved evidence only,
through the verified loaders, and writes whitelisted fields, never whole files:

- `datasets/<name>-<arm>.jsonl`: every retained item of each arm's collection. Each line is
  the seven-field payload with its envelope: item and trace ids, category, setup and
  version line, slot, prompt variant and hash, timestamp, cited section ids and quotes.
- `traces/<name>-<arm>.jsonl`: each retained item's lineage (trace, attempt, parent
  attempt, run, prompt hash, sampler seed, timestamp).
- `gate/<run-id>.json`: each gated batch's gate figures (drops and pass rates per check,
  duplicates, per-category counts, retained ids, threshold, embedding model name).
- `labels/<name>.jsonl`: Chad's frozen blind labels: blind id, arm, trace id, rubric
  version, timestamp, reviewer and the six decisions. Never the notes.
- `judge/<name>.jsonl`: each completed judge attempt: blind id, attempt ids, validity and
  the six decisions with their reasons. Never the judge's input or model identity.
- `charts/<name>/`: the B9 report (`data.json` and the charts), copied as written.
- `MANIFEST.json`: the SHA-256 of every file above, and the sources they came from.

Never exported: model names and hashes, endpoints, credential sources, raw completions,
the judge's input, label notes and anything under `data/`. Before anything is moved into
place, every exported text file is scanned for home paths, mount paths, IP addresses and
credential-file names; one hit refuses the whole export. The export is written once: an
existing `MANIFEST.json` refuses it.
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import tempfile
from pathlib import Path

from bonsai_help.analysis import item_rows
from bonsai_help.assessment import _source, load_assessment
from bonsai_help.collection import (
    DOC_SOURCES,
    FIXTURES,
    load_collection,
    summarize,
    verified_batches,
)
from bonsai_help.doc_sources import load_config
from bonsai_help.human_reference import load_reference
from bonsai_help.tracing import now, read_records

SCHEMA_VERSION = "1"
MANIFEST = "MANIFEST.json"
PAYLOAD = (
    "question",
    "answer",
    "equipment_problem",
    "tools_required",
    "steps",
    "safety_info",
    "tips",
)
GATE_FIELDS = (
    "run_id",
    "run_status",
    "input_count",
    "slot_count",
    "exhausted_slots",
    "drops_per_check",
    "pass_rates_per_check",
    "pass_rates_denominator",
    "exact_duplicates",
    "near_duplicates",
    "per_category",
    "distribution",
    "retained_ids",
    "gate_pass_rate",
    "gate_pass_rate_denominator",
    "threshold",
    "embedding_model",
)
FORBIDDEN = (
    # A home path, except a placeholder such as `/Users/{YOUR_USER}/` from the pinned docs.
    re.compile(r"/home/(?!\{)"),
    re.compile(r"/Users/(?!\{)"),
    re.compile(r"/mnt/"),
    re.compile(r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"),
    re.compile(r"localhost"),
    re.compile(r"\.key\b"),
    re.compile(r"\.gguf\b", re.IGNORECASE),
    re.compile(r"\.env\b"),
    re.compile(r"api[_-]?key", re.IGNORECASE),
)


class SubmissionError(ValueError):
    pass


def _write_jsonl(path: Path, records: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "".join(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n" for r in records),
        encoding="utf-8",
    )


def _write_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def dataset_record(item: dict) -> dict:
    payload = item["item"]
    return {
        "item_id": item["item_id"],
        "trace_id": item["trace_id"],
        "category": item["category"],
        "setup_id": item["setup_id"],
        "version_line": item["version_line"],
        "slot_id": item["slot_id"],
        "prompt_variant": item["prompt_variant"],
        "prompt_hash": item["prompt_hash"],
        "generated_at": item["generated_at"],
        "cited_section_ids": [s["id"] for s in item["cited_sections"]],
        "quotes": [{"section_id": q["section_id"], "text": q["text"]} for q in item["quotes"]],
        "payload": {field: payload[field] for field in PAYLOAD},
    }


def trace_record(item: dict) -> dict:
    return {
        "trace_id": item["trace_id"],
        "item_id": item["item_id"],
        "attempt_id": item["attempt_id"],
        "parent_attempt_id": item["parent_attempt_id"],
        "run_id": item["run_id"],
        "prompt_hash": item["prompt_hash"],
        "sampler_seed": item["sampler_seed"],
        "generated_at": item["generated_at"],
    }


def gate_record(report: dict) -> dict:
    return {field: report.get(field) for field in GATE_FIELDS}


def label_records(root: Path, assessment_id: str) -> list[dict]:
    made = load_assessment(
        root, assessment_id, fixtures_dir=FIXTURES, doc_config=load_config(DOC_SOURCES)
    )
    labels = load_reference(made)["labels"]
    rows = {r["blind_id"]: r for r in item_rows(root, assessment_id)}
    return [
        {
            "blind_id": blind_id,
            "arm": rows[blind_id]["arm"],
            "category": rows[blind_id]["category"],
            "slot_id": rows[blind_id]["slot_id"],
            "trace_id": labels[blind_id]["trace_id"],
            "label_id": labels[blind_id]["label_id"],
            "rubric_version": labels[blind_id]["rubric_version"],
            "timestamp": labels[blind_id]["timestamp"],
            "reviewer": labels[blind_id]["reviewer"],
            "decisions": rows[blind_id]["decisions"],
        }
        for blind_id in made.manifest["display_order"]
    ]


def judge_records(root: Path, assessment_id: str, judge_run_id: str) -> list[dict]:
    path = Path(root) / "assessments" / assessment_id / "judges" / judge_run_id / "attempts.jsonl"
    out = []
    for record in read_records(path):
        if record.get("event") != "attempt_completed":
            continue
        judgment = record.get("judgment") or {}
        out.append(
            {
                "judge_run_id": judge_run_id,
                "blind_id": record["blind_id"],
                "attempt_id": record["attempt_id"],
                "attempt_number": record["attempt_number"],
                "parent_attempt_id": record["parent_attempt_id"],
                "valid": record["valid"],
                "completed_at": record.get("completed_at"),
                "judgment": {
                    d: {"decision": v["decision"], "reason": v["reason"]}
                    for d, v in judgment.items()
                },
            }
        )
    return out


def scan(directory: Path) -> list[str]:
    """Every exported text file's lines that match a forbidden pattern."""
    hits = []
    for path in sorted(directory.rglob("*")):
        if not path.is_file() or path.suffix not in (".json", ".jsonl", ".md"):
            continue
        for number, line in enumerate(path.read_text("utf-8").splitlines(), 1):
            for pattern in FORBIDDEN:
                if pattern.search(line):
                    hits.append(f"{path.relative_to(directory)}:{number}: {pattern.pattern}")
    return hits


def _export_comparison(root: Path, spec: dict, staging: Path, sources: list[dict]) -> None:
    name = spec["name"]
    manifest = json.loads(
        (root / "assessments" / spec["assessment_id"] / "manifest.json").read_text("utf-8")
    )
    for source in manifest["sources"]:
        meta, _ = _source(root, source["cohort_id"])
        collection_id = meta["collection_id"]
        _, collection = load_collection(root, collection_id)
        summary = summarize(root, collection)
        if summary["status"] != "ready":
            raise SubmissionError(f"collection {collection_id} is not ready")
        members = summary["members"]
        arm = source["arm"]
        _write_jsonl(
            staging / "datasets" / f"{name}-{arm}.jsonl", [dataset_record(m) for m in members]
        )
        _write_jsonl(staging / "traces" / f"{name}-{arm}.jsonl", [trace_record(m) for m in members])
        for batch in verified_batches(root, collection):
            if batch.get("gate") is not None:
                _write_json(
                    staging / "gate" / f"{batch['run_id']}.json", gate_record(batch["gate"])
                )
        sources.append(
            {
                "comparison": name,
                "arm": arm,
                "cohort_id": source["cohort_id"],
                "collection_id": collection_id,
                "collection_sha256": collection["sha256"],
                "retained": len(members),
            }
        )
    _write_jsonl(staging / "labels" / f"{name}.jsonl", label_records(root, spec["assessment_id"]))
    _write_jsonl(
        staging / "judge" / f"{name}.jsonl",
        judge_records(root, spec["assessment_id"], spec["judge_run_id"]),
    )
    report = root / "reports" / spec["report_id"]
    if not (report / "data.json").is_file():
        raise SubmissionError(f"B9 report {spec['report_id']!r} is missing; run `analysis` first")
    shutil.copytree(report, staging / "charts" / name)


def export_submission(root: Path, spec_path: Path, target: Path) -> dict:
    root, target = Path(root), Path(target)
    if (target / MANIFEST).exists():
        raise SubmissionError(f"{target}/{MANIFEST} exists; the submission is written once")
    spec = json.loads(Path(spec_path).read_text("utf-8"))
    target.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=".submission-", dir=target.parent))
    try:
        sources: list[dict] = []
        for comparison in spec["comparisons"]:
            _export_comparison(root, comparison, staging, sources)
        hits = scan(staging)
        if hits:
            raise SubmissionError("private-detail scan refused the export:\n" + "\n".join(hits))
        files = {
            str(p.relative_to(staging)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(staging.rglob("*"))
            if p.is_file()
        }
        manifest = {
            "schema_version": SCHEMA_VERSION,
            "created_at": now(),
            "spec": spec,
            "sources": sources,
            "files": files,
        }
        _write_json(staging / MANIFEST, manifest)
        for path in sorted(staging.iterdir()):
            if (target / path.name).exists():
                raise SubmissionError(f"{target / path.name} exists; inspect it")
        for path in sorted(staging.iterdir()):
            shutil.move(str(path), str(target / path.name))
    finally:
        shutil.rmtree(staging, ignore_errors=True)
    return manifest


def add_commands(commands) -> None:
    sub = commands.add_parser(
        "export-submission",
        help="write the curated submission set and its hash manifest into submission/ (once)",
    )
    sub.add_argument("--spec", type=Path, default=Path("config/submission.json"))
    sub.add_argument("--target", type=Path, default=Path("submission"))
    sub.add_argument("--artifact-root", type=Path, default=Path("runs"))


def run(args) -> int:
    import sys

    try:
        manifest = export_submission(args.artifact_root, args.spec, args.target)
    except (ValueError, OSError, KeyError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(manifest['files'])} files and {MANIFEST} into {args.target}/")
    return 0


def replay(target: Path) -> list[dict]:
    """Verify `MANIFEST.json` and recompute each comparison's headline figures from the
    exported labels; refuse any difference from the exported B9 data table."""
    from bonsai_help.analysis import arm_figures

    target = Path(target)
    manifest = json.loads((target / MANIFEST).read_text("utf-8"))
    for name, expected in manifest["files"].items():
        path = target / name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise SubmissionError(f"{name} is missing or differs from {MANIFEST}")
    results = []
    for comparison in manifest["spec"]["comparisons"]:
        name = comparison["name"]
        labels = read_records(target / "labels" / f"{name}.jsonl")
        figures = arm_figures(labels)
        charted = json.loads((target / "charts" / name / "data.json").read_text("utf-8"))
        if json.dumps(figures, sort_keys=True) != json.dumps(charted["figures"], sort_keys=True):
            raise SubmissionError(f"{name}: recomputed figures differ from the charted ones")
        arms = figures["arms"]
        results.append(
            {
                "comparison": name,
                "assessment_id": comparison["assessment_id"],
                "baseline_pass": arms["baseline"]["overall_pass"],
                "corrected_pass": arms["corrected"]["overall_pass"],
                "improvement_ratio": figures["improvement_ratio"],
                "targets": figures["targets"],
            }
        )
    return results


def add_replay_command(commands) -> None:
    sub = commands.add_parser(
        "replay-submission",
        help="verify submission/ against its manifest and recompute its figures (no model)",
    )
    sub.add_argument("--target", type=Path, default=Path("submission"))


def run_replay(args) -> int:
    import sys

    try:
        results = replay(args.target)
    except (ValueError, OSError, KeyError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"{args.target}/{MANIFEST}: every file matches its SHA-256")
    for r in results:
        b, c = r["baseline_pass"], r["corrected_pass"]
        ratio = r["improvement_ratio"]
        print(
            f"{r['comparison']} ({r['assessment_id']}): baseline pass {b['count']}/{b['n']}, "
            f"corrected pass {c['count']}/{c['n']} "
            f"({c['interval'][0]:.1%} to {c['interval'][1]:.1%}), improvement ratio "
            + ("undefined" if ratio is None else f"{ratio:.2f}")
            + f"; targets met: pass {r['targets']['corrected_pass_met']}, "
            f"ratio {r['targets']['improvement_ratio_met']}"
        )
    return 0
