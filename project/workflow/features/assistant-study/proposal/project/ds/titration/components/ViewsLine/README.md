The line under an analysis head: the views on the left, the parameters and data freshness on the right.

**Use when** under the page head of every analysis page (Editor, Document, Runs, History). It is the only place parameters are set.

**You provide** `tn-viewbar` holding a `tn-segmented` (views, with counts) and `tn-params`: a label span, a `tn-param` button per parameter (Period, Service line), then `tn-sep` and "Data as of 2026-10-06 04:12". When a parameter changed after the last run add `tn-params__changed` with "Changed, run to refresh".

**Do** keep the order Period, Service line, data stamp, state.
**Don't** hide the data stamp or add filters that are not parameters of the analysis.

**Decided in** Analysis refinement, 2026-10-08: parameters and freshness belong to the whole analysis, so they sit above every view, not inside one.
**Tokens:** `--surface-border`, `--input-bg`, `--muted`, `--text-strong`, `--warn` (changed), `--outline` (separator).
