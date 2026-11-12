# Ticket 02 · The remaining eight kinds

Feature: `analysis-chart-kinds` · Epic: `03-adapter-and-gallery` · Size: M · Depends on: `03-adapter-and-gallery/01-adapter-theme-and-series-kinds`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-chart-kinds/brief.md` (sections "Decisions from the briefing" and "Chart catalog"; it is the contract of this feature)
- `AGENTS.md` (rules 1, 2, 9, 13)
- `.agents/skills/ui/SKILL.md` (l.33 tokens never hex, l.42, l.70, l.101–104)
- `docs/decisions/0030-echarts-behind-a-chart-adapter.md`
- `docs/design/01-design-system.md` l.39 and §7 (series order, rate axes, trust caption), `docs/design/mockups/design-system/components/ChartFrame/README.md`
- `packages/ui/src/components/chart/` (`chart-from-spec.tsx`, the catalog from epic 02, `chart-spec.ts`), `packages/ui/src/charts.ts`, `packages/ui/package.json`
- Apache ECharts documentation for the installed version (tree-shakable `echarts/core` imports, `SVGRenderer`, theme registration): look it up, do not rely on memory
- `packages/ui/src/components/chart/echarts/` as left by ticket 01

## Requirement

The adapter draws the eight kinds that ticket 01 left out, with the same theme and states:

- `scatter`: one mark per row at (x, y); groups coloured by series token in order of first appearance.
- `bubble`: scatter with the mark's area following `size.field`.
- `histogram`: one bar per bin from `bin.startField` to `bin.endField` on a numeric x axis; bars touch.
- `box-plot`: one box per category with whiskers at min and max and a line at the median.
- `heatmap`: one cell per (x, y) pair; the value is shown by steps of one hue taken from the tokens (no gradient fill inside a cell) with a legend of the steps.
- `funnel`: one step per row in row order, widths proportional to the value, each labelled with its value.
- `waterfall`: floating bars for signed changes, rows marked by `totalField` drawn from zero; rises and falls told apart by token, not only by position.
- `control`: the series as a line with marks, plus the center, upper and lower limits as lines labelled at their end; marks outside the limits are drawn with the alert token.

After this ticket `ChartFromSpec` draws all fifteen kinds; no valid spec falls into the invalid-spec state.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the adapter tests, when `pnpm --filter @helios/ui exec vitest run --reporter=verbose src/components/chart/echarts` runs, then it is green and the output names each of the fifteen kinds; each test renders the kind and finds an `svg` element.
2. Given a valid spec of every kind in the cases file (`issues: []`), when it is rendered by `ChartFromSpec` in a test, then none shows "This chart could not be drawn"; that test is named "every valid case draws".
3. Given the repository, then imports of `echarts` are only under the adapter folder and the folder has no colour literal.
4. `pnpm --filter @helios/ui check` and `test` exit 0.

## Constraints

- Same as ticket 01: tokens only, no gradients, no 3D, no dual axes, modular imports, SVG renderer.
- A chart only draws: no binning, quartile or limit computation in the adapter (decision 10).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The gallery, old-file removal, `apps/web`.
- Kinds outside the fifteen.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
