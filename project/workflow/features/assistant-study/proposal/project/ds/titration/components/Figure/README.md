A report figure: a chart or table bound to a run, with a caption that cites its binding.

**Use when** a report shows a chart or table. Reports cite runs, never live queries, so every figure names its run, version and data cut.

**You provide** a `figure.tn-figure` with a `tn-figure__frame` holding the chart, and a `figcaption.tn-figure__caption` reading "Bound to run run_01JA7Q… · v1.3.0 · data as of 2026-10-06 04:12". For a newer run use `tn-figure--newer-run`; for a missing source use `tn-figure--broken`.

**Do** state the reason in the caption ("Newer run available") with an action to update it.
**Don't** let a figure re-run on open, drop the data cut, or change a bound figure's data without an explicit update.

**Tokens:** `--surface`, `--surface-border`, `--muted` (caption), `--warn` and `--danger` (non-normal captions), `--accent-text` (links), chart tokens from ChartFrame.
