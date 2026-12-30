A card that frames one chart: title, "data as of" caption, legend, plot and an optional footnote.

**Use when** showing a trend or comparison. Series use `--series-1` to `--series-6` in order; gridlines are dashed 2/4 in `--grid-line`; axis labels are 10px/500 muted with tabular figures.

**You provide** an inline SVG using `tn-chart__grid`, `tn-chart__axis` and `tn-chart__s1..s6`, a `tn-chart__legend` whose keys carry `tn-chart__key--2..6`, and the data-as-of caption.

**Do** label line ends directly, start y at a meaningful baseline, and cap at six series.
**Don't** use 3D, gradients, shadows, dual axes or color as the only way to tell series apart (end labels and the legend carry names).

**Tokens:** `--series-1..6`, `--grid-line`, `--muted`, `--text-strong`, `--surface`.
