"""B9 analysis: the five course charts and their data table, from saved evidence only.

`bonsai-help analysis` reads one arm assessment (baseline and corrected) through the
verified loaders: `load_assessment`, its frozen human reference (`load_reference`), its
key (`load_key`) and the source cohorts and collections. Optionally it also reads a
calibration report (`calibration.load_report`, main report only) and development
assessments for a diagnostic trail. It never generates, judges or calls an endpoint, and
it writes one new directory, `reports/<report-id>/` under the artifact root, never an
existing one.

What it writes:

- `data.json`: every figure the charts draw, each a count with its n and an exact 95%
  Clopper-Pearson interval. Per item it holds only the blind id, arm, category, slot and
  the six decisions, never label notes, item text or model details.
- `pass-rates.png`: overall pass rate per arm, with the course's 80% target.
- `heatmap.png`: failures per category and dimension, per arm, as counts (k/n).
- `agreement.png`: human/judge agreement per dimension, with the 80% target, titled with
  the report's status (Phase A was not met, so it is never calibration).
- `categories.png`: retained items per category in each arm's collection, against the
  uniform 20% target.
- `paired.png`: failures per dimension, baseline beside corrected.
- `trail.png` (only with `--trail`): overall pass on development assessments, marked
  diagnostic.

An item passes overall only if all six decisions pass. An unresolved decision is refused
here (every frozen reference this reads has none); it is never counted as a pass.
"""

from __future__ import annotations

import json
import os
import shutil
import tempfile
from pathlib import Path

from bonsai_help import calibration
from bonsai_help.assessment import _source, load_assessment, load_key
from bonsai_help.collection import DOC_SOURCES, FIXTURES, collection_status
from bonsai_help.doc_sources import CATEGORIES, load_config
from bonsai_help.evaluation_schemas import DIMENSIONS
from bonsai_help.human_reference import load_reference
from bonsai_help.stats import clopper_pearson
from bonsai_help.tracing import now

SCHEMA_VERSION = "1"
ARMS = ("baseline", "corrected")
TARGET_PASS = 0.80
TARGET_AGREEMENT = 0.80
CHARTS = ("pass-rates", "heatmap", "agreement", "categories", "paired")


class AnalysisError(ValueError):
    pass


def rate(count: int, n: int) -> dict:
    """A count with its n, rate and exact 95% interval; undefined when n is 0."""
    if n == 0:
        return {"count": count, "n": 0, "rate": None, "interval": None}
    low, high = clopper_pearson(count, n)
    return {"count": count, "n": n, "rate": count / n, "interval": [low, high]}


def item_rows(root: Path, assessment_id: str) -> list[dict]:
    """One row per labeled item: blind id, arm, category, slot and the six decisions."""
    made = load_assessment(
        root, assessment_id, fixtures_dir=FIXTURES, doc_config=load_config(DOC_SOURCES)
    )
    reference = load_reference(made)
    key = load_key(root, assessment_id)
    records: dict[tuple[int, str], dict] = {}
    for index, source in enumerate(made.manifest["sources"]):
        _, items = _source(root, source["cohort_id"])
        records |= {(index, item["item_id"]): item for item in items}
    rows = []
    for blind_id in made.manifest["display_order"]:
        entry = key[blind_id]
        record = records[(entry["source_index"], entry["item_id"])]
        decisions = reference["labels"][blind_id]["decisions"]
        if any(decisions.get(d) not in (0, 1) for d in DIMENSIONS):
            raise AnalysisError(f"{assessment_id} {blind_id}: an unresolved decision")
        rows.append(
            {
                "blind_id": blind_id,
                "arm": entry["arm"],
                "category": record["category"],
                "slot_id": record["slot_id"],
                "decisions": {d: decisions[d] for d in DIMENSIONS},
            }
        )
    return rows


def passed(row: dict) -> bool:
    return all(row["decisions"][d] == 1 for d in DIMENSIONS)


def summarize(rows: list[dict]) -> dict:
    """Overall pass and per-dimension failures, with intervals, for a set of rows."""
    n = len(rows)
    return {
        "overall_pass": rate(sum(passed(r) for r in rows), n),
        "failures": {d: rate(sum(r["decisions"][d] == 0 for r in rows), n) for d in DIMENSIONS},
    }


def arm_figures(rows: list[dict]) -> dict:
    arms = sorted({r["arm"] for r in rows})
    if arms != sorted(ARMS):
        raise AnalysisError(f"expected a baseline and a corrected arm, found {arms}")
    figures: dict = {"arms": {}, "segments": {}}
    for arm in ARMS:
        mine = [r for r in rows if r["arm"] == arm]
        figures["arms"][arm] = summarize(mine)
        figures["segments"][arm] = {
            category: summarize([r for r in mine if r["category"] == category])
            for category in CATEGORIES
        }
    baseline = figures["arms"]["baseline"]["overall_pass"]
    corrected = figures["arms"]["corrected"]["overall_pass"]
    base_fail = 1 - baseline["rate"]
    corr_fail = 1 - corrected["rate"]
    figures["improvement_ratio"] = None if base_fail == 0 else (base_fail - corr_fail) / base_fail
    figures["targets"] = {
        "corrected_overall_pass_minimum": TARGET_PASS,
        "improvement_ratio_strictly_above": 0.80,
        "corrected_pass_met": corrected["rate"] >= TARGET_PASS,
        "improvement_ratio_met": figures["improvement_ratio"] is not None
        and figures["improvement_ratio"] > 0.80,
    }
    return figures


def category_distribution(root: Path, assessment_id: str) -> dict:
    """Retained items per category in each arm's collection (the gate's output)."""
    manifest = json.loads(
        (Path(root) / "assessments" / assessment_id / "manifest.json").read_text("utf-8")
    )
    out = {}
    for source in manifest["sources"]:
        meta, _ = _source(root, source["cohort_id"])
        status = collection_status(root, meta["collection_id"])
        counts = {c: status["counts"].get(c, 0) for c in CATEGORIES}
        total = sum(counts.values())
        out[source["arm"]] = {
            "collection_id": meta["collection_id"],
            "retained": total,
            "per_category": {c: rate(k, total) for c, k in counts.items()},
        }
    return out


def agreement_figures(root: Path, assessment_id: str, report_id: str) -> dict:
    report = calibration.load_report(root, assessment_id, report_id)
    return {
        "report_id": report_id,
        "status": report["status"],
        "judge_run_id": report["judge_run_id"],
        "dimensions": {
            d: rate(report["dimensions"][d]["matching"], report["dimensions"][d]["n"])
            for d in DIMENSIONS
        },
    }


def trail_figures(root: Path, entries: list[tuple[str, str]]) -> list[dict]:
    """Development assessments in order, each summarized on its own items (diagnostic)."""
    out = []
    for assessment_id, label in entries:
        rows = item_rows(root, assessment_id)
        out.append({"label": label, "assessment_id": assessment_id} | summarize(rows))
    return out


def _interval_error(figure: dict) -> tuple[float, float]:
    low, high = figure["interval"]
    return figure["rate"] - low, high - figure["rate"]


def _bar_labels(ax, bars, figures: list[dict]) -> None:
    """Each bar's count/n: inside a tall bar, just above a short or empty one."""
    for bar, figure in zip(bars, figures, strict=True):
        tall = bar.get_height() >= 0.08
        ax.annotate(
            f"{figure['count']}/{figure['n']}",
            (bar.get_x() + bar.get_width() / 2, 0.02 if tall else bar.get_height() + 0.01),
            ha="center",
            va="bottom",
            fontsize=8,
            color="white" if tall else "black",
        )


def draw(data: dict, directory: Path) -> list[str]:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    written = []
    colors = {"baseline": "#7a7a7a", "corrected": "#2f6db5"}
    subtitle = data["assessment_id"]

    def save(fig, name: str) -> None:
        fig.tight_layout()
        fig.savefig(directory / f"{name}.png", dpi=150)
        plt.close(fig)
        written.append(f"{name}.png")

    arms = data["figures"]["arms"]

    fig, ax = plt.subplots(figsize=(5, 4))
    overall = [arms[a]["overall_pass"] for a in ARMS]
    bars = ax.bar(
        ARMS,
        [f["rate"] for f in overall],
        yerr=list(zip(*[_interval_error(f) for f in overall], strict=True)),
        color=[colors[a] for a in ARMS],
        capsize=6,
    )
    _bar_labels(ax, bars, overall)
    ax.axhline(TARGET_PASS, color="#c0392b", linestyle="--", label="target 80%")
    ax.set_ylim(0, 1)
    ax.set_ylabel("overall pass rate (95% interval)")
    ratio = data["figures"]["improvement_ratio"]
    ratio_text = "undefined" if ratio is None else f"{ratio:.2f}"
    ax.set_title(f"Overall pass, human labels\n{subtitle}; improvement ratio {ratio_text}")
    ax.legend(loc="upper left", fontsize=8)
    save(fig, "pass-rates")

    segments = data["figures"]["segments"]
    fig, axes = plt.subplots(1, 2, figsize=(11, 4), sharey=True)
    for ax, arm in zip(axes, ARMS, strict=True):
        grid = [
            [
                segments[arm][c]["failures"][d]["rate"]
                if segments[arm][c]["failures"][d]["n"]
                else float("nan")
                for d in DIMENSIONS
            ]
            for c in CATEGORIES
        ]
        image = ax.imshow(grid, vmin=0, vmax=1, cmap="Reds", aspect="auto")
        for i, c in enumerate(CATEGORIES):
            for j, d in enumerate(DIMENSIONS):
                cell = segments[arm][c]["failures"][d]
                ax.text(j, i, f"{cell['count']}/{cell['n']}", ha="center", va="center", fontsize=8)
        ax.set_xticks(range(len(DIMENSIONS)), DIMENSIONS)
        ax.set_yticks(range(len(CATEGORIES)), CATEGORIES)
        ax.set_title(f"{arm}: failures (count/n)")
    fig.colorbar(image, ax=axes, label="failure rate")
    fig.suptitle(f"Failures by category and dimension, human labels ({subtitle})")
    fig.savefig(directory / "heatmap.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    written.append("heatmap.png")

    agreement = data.get("agreement")
    fig, ax = plt.subplots(figsize=(7, 4.5))
    if agreement:
        figures = [agreement["dimensions"][d] for d in DIMENSIONS]
        bars = ax.bar(
            DIMENSIONS,
            [f["rate"] for f in figures],
            yerr=list(zip(*[_interval_error(f) for f in figures], strict=True)),
            color="#6c5b7b",
            capsize=5,
        )
        _bar_labels(ax, bars, figures)
        ax.axhline(TARGET_AGREEMENT, color="#c0392b", linestyle="--", label="target 80%")
        ax.legend(loc="upper left", fontsize=8)
        status = agreement["status"]
        note = "Phase A not met; not calibration" if status != "accepted" else status
        ax.set_title(f"Human/judge agreement by dimension, {agreement['report_id']}\n({note})")
    else:
        ax.text(0.5, 0.5, "no calibration report given", ha="center", va="center")
        ax.set_title("Human/judge agreement by dimension")
    ax.set_ylim(0, 1)
    ax.set_ylabel("agreement (95% interval)")
    save(fig, "agreement")

    distribution = data["categories"]
    fig, ax = plt.subplots(figsize=(8, 4))
    width = 0.38
    for offset, arm in ((-width / 2, "baseline"), (width / 2, "corrected")):
        shares = [distribution[arm]["per_category"][c] for c in CATEGORIES]
        bars = ax.bar(
            [i + offset for i in range(len(CATEGORIES))],
            [s["rate"] for s in shares],
            width,
            label=f"{arm} ({distribution[arm]['retained']} retained)",
            color=colors[arm],
        )
        _bar_labels(ax, bars, shares)
    ax.axhline(0.20, color="#c0392b", linestyle="--", label="target 20%")
    ax.set_ylim(0, 0.45)
    ax.set_xticks(range(len(CATEGORIES)), CATEGORIES, rotation=20, ha="right", fontsize=8)
    ax.set_ylabel("share of retained items")
    ax.set_title(f"Category distribution after the gate ({subtitle})")
    ax.legend(fontsize=8)
    save(fig, "categories")

    fig, ax = plt.subplots(figsize=(8, 4))
    for offset, arm in ((-width / 2, "baseline"), (width / 2, "corrected")):
        fails = [arms[arm]["failures"][d] for d in DIMENSIONS]
        bars = ax.bar(
            [i + offset for i in range(len(DIMENSIONS))],
            [f["rate"] for f in fails],
            width,
            yerr=list(zip(*[_interval_error(f) for f in fails], strict=True)),
            capsize=4,
            label=arm,
            color=colors[arm],
        )
        _bar_labels(ax, bars, fails)
    ax.set_xticks(range(len(DIMENSIONS)), DIMENSIONS)
    ax.set_ylim(0, 1)
    ax.set_ylabel("failure rate (95% interval)")
    ax.set_title(f"Failures per dimension, before and after, human labels ({subtitle})")
    ax.legend(fontsize=8)
    save(fig, "paired")

    trail = data.get("trail")
    if trail:
        fig, ax = plt.subplots(figsize=(7, 4))
        figures = [t["overall_pass"] for t in trail]
        bars = ax.bar(
            [t["label"] for t in trail],
            [f["rate"] for f in figures],
            yerr=list(zip(*[_interval_error(f) for f in figures], strict=True)),
            color="#e67e22",
            capsize=5,
        )
        _bar_labels(ax, bars, figures)
        ax.axhline(TARGET_PASS, color="#c0392b", linestyle="--", label="target 80%")
        ax.set_ylim(0, 1)
        ax.set_ylabel("overall pass rate (95% interval)")
        ax.set_title(
            "Development trail, human labels (diagnostic, not assessed evidence)\n"
            "each round on its own labeled items; slot sets differ slightly"
        )
        ax.legend(fontsize=8)
        save(fig, "trail")
    return written


def write_analysis(
    root: Path,
    assessment_id: str,
    report_id: str,
    *,
    judge_report: str | None = None,
    trail: list[tuple[str, str]] = (),
) -> dict:
    """Compute the figures, draw the charts and write `reports/<report-id>/` once."""
    root = Path(root)
    if not report_id or "/" in report_id or report_id.startswith("."):
        raise AnalysisError(f"invalid report id {report_id!r}")
    target = root / "reports" / report_id
    if target.exists():
        raise AnalysisError(f"report {report_id!r} already exists; choose a new id")
    rows = item_rows(root, assessment_id)
    data = {
        "schema_version": SCHEMA_VERSION,
        "report_id": report_id,
        "created_at": now(),
        "assessment_id": assessment_id,
        "source": "Chad's frozen blind labels; counts with exact 95% Clopper-Pearson intervals",
        "items": rows,
        "figures": arm_figures(rows),
        "categories": category_distribution(root, assessment_id),
        "agreement": agreement_figures(root, assessment_id, judge_report) if judge_report else None,
        "trail": trail_figures(root, list(trail)) if trail else None,
    }
    target.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=f".{report_id}-", dir=target.parent))
    try:
        data["charts"] = draw(data, staging)
        (staging / "data.json").write_text(
            json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        os.rename(staging, target)
    except BaseException:
        shutil.rmtree(staging, ignore_errors=True)
        raise
    return data


def add_commands(commands) -> None:
    sub = commands.add_parser(
        "analysis",
        help="write the five B9 charts and their data table for an arm assessment (once)",
    )
    sub.add_argument("--assessment-id", required=True, help="a frozen arm assessment")
    sub.add_argument("--report-id", required=True, help="new id: writes reports/<id>/")
    sub.add_argument("--judge-report", help="calibration report id on that assessment")
    sub.add_argument(
        "--trail",
        action="append",
        default=[],
        metavar="ASSESSMENT=LABEL",
        help="a development assessment for the diagnostic trail chart (repeatable, in order)",
    )
    sub.add_argument("--artifact-root", type=Path, default=Path("runs"))


def run(args) -> int:
    import sys

    trail = []
    for value in args.trail:
        assessment_id, sep, label = value.partition("=")
        if not sep or not assessment_id or not label:
            print(f"error: --trail expects ASSESSMENT=LABEL, not {value!r}", file=sys.stderr)
            return 2
        trail.append((assessment_id, label))
    try:
        data = write_analysis(
            args.artifact_root,
            args.assessment_id,
            args.report_id,
            judge_report=args.judge_report,
            trail=trail,
        )
    except ModuleNotFoundError as exc:
        print(f"error: {exc.name} is missing; run with `uv run --extra analysis`", file=sys.stderr)
        return 2
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    arms = data["figures"]["arms"]
    for arm in ARMS:
        o = arms[arm]["overall_pass"]
        print(f"{arm}: overall pass {o['count']}/{o['n']}")
    ratio = data["figures"]["improvement_ratio"]
    print("improvement ratio:", "undefined" if ratio is None else f"{ratio:.2f}")
    print(f"wrote {args.artifact_root}/reports/{args.report_id}/ ({', '.join(data['charts'])})")
    return 0
