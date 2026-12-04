# Submission set

The curated course submission for Mini Project 1. `bonsai-help export-submission` writes
it once from `config/submission.json`, and `MANIFEST.json` holds the SHA-256 of every
file. To check the files and recompute every headline figure, with no model, no
credentials and no raw runs:

```bash
uv run --locked bonsai-help replay-submission
```

Two pre-registered comparisons on the assessed split, each scored by Chad's blind labels
on 20 items per arm. Neither met the course targets (see the repository README):

- `b8`: generator v1.1 (baseline) against v1.2 (one targeted change), `b8-blind-1`.
- `v2`: generator v1.1 (fresh baseline) against the v2 rewrite, `v2-blind-1`.

| Folder | Contents |
| --- | --- |
| `datasets/<comparison>-<arm>.jsonl` | Every item the gate retained: the seven-field payload with its envelope (ids, category, setup, slot, prompt hash, cited sections and quotes) |
| `traces/<comparison>-<arm>.jsonl` | Each item's lineage: trace, attempt, parent attempt, run, prompt hash, seed |
| `gate/<run-id>.json` | The first-pass gate's figures per batch |
| `labels/<comparison>.jsonl` | Chad's frozen blind labels: the six decisions per item, with trace id, rubric version and timestamp (never his notes) |
| `judge/<comparison>.jsonl` | The judge's six decisions and reasons per item. Phase A was not met, so these are not calibrated |
| `charts/<comparison>/` | The five B9 charts and `data.json`; `charts/v2/trail.png` is the development trail, which is diagnostic only |
| `MANIFEST.json` | SHA-256 of every file, the spec and the source collections |

The iteration log is [`docs/ITERATION-LOG.md`](../docs/ITERATION-LOG.md). Raw attempt logs
and scratch runs stay outside Git (open item O-5, decided November 21, 2026).

## License

The generated datasets (the baseline and corrected JSONL files) are licensed under
[Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/).
They are derived in part from the Blender Manual (Blender Documentation Team,
CC BY-SA 4.0) and the Bonsai documentation (IfcOpenShell contributors,
GPL-3.0-or-later). Full source attribution is in the repository's
[`NOTICE.md`](../NOTICE.md).

Verbatim text quoted from the Bonsai documentation or the Blender Manual, wherever
it appears in this folder (including inside the datasets, and cited sections inside
traces or judge records), keeps its source license: GPL-3.0-or-later for Bonsai, CC BY-SA 4.0 for
the Blender Manual. The rest of this folder is course work shared for assessment and
portfolio use (see `docs/DECISIONS.md`).
