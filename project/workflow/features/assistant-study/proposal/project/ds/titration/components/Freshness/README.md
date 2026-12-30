A data-cut indicator: a status dot, the words "Data as of" with the timestamp, and the lag.

**Use when** any figure, chart, table or report depends on a data cut. Put it in card heads, chart captions and run headers.

**You provide** the timestamp as `2026-10-06 04:12`, the lag in `tn-freshness__lag`, and a state class: `tn-freshness--lagging` or `--stale`; the default is fresh.

**Do** show the lag as text ("2 h behind") so the dot never carries meaning alone, and link it to the run.
**Don't** hide the indicator when data is fresh, or round the time.

**Tokens:** `--ok`, `--warn`, `--danger` for the dot and lag, `--muted` for the label, `dense-12` with tabular figures.
