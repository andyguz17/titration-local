A 28px-high inline trend line in series-1 with no axes, labels or fill.

**Use when** a tile or table cell needs the shape of a trend next to a number. It shows direction and rhythm, not values.

**You provide** an inline SVG with a `viewBox`, `preserveAspectRatio="none"`, a single `polyline` of `tn-sparkline__line`, and an `aria-label` that names the series and period. The newest point may carry a `tn-sparkline__end` dot.

**Do** scale to the data range of the window and keep 1.5px strokes.
**Don't** add gradients, areas, gridlines, tooltips or more than one line; a second series needs a ChartFrame.

**Tokens:** `--series-1` stroke, `--grid-line` for an optional dashed baseline.
