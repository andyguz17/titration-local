# Ticket 01 · Charts draw at one CSS pixel per unit

Feature: `analysis-ui-polish` · Epic: `04-chart-scale` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 15)
- `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`, `docs/decisions/0012-helios-ui-component-library.md` (charts are the library's own SVG on d3-scale)
- `docs/design/01-design-system.md` §7 and the `tn-chart` line; `docs/design/mockups/analysis/Workbook-Document.dc.html` and `Workbook-Editor.dc.html` (as epic 01 leaves them: `width="1000" height="200"` / `width="900" height="200"`, labels 10px and 11px)
- `packages/ui/src/components/chart/chart-geometry.ts` (recipes in viewBox units), `chart-plot.tsx` (the SVG, `viewBox`, `maxHeight`, `plotMaxWidth`, font sizes), `chart-from-spec.tsx`, `chart.tsx` (frame, legend, tooltip), `chart.fixture.tsx`, `chart.test.tsx`, `chart-from-spec.stories.tsx`
- Consumers (unchanged, read to know the containers): `apps/web/src/pages/analyses/BlockOutputView.tsx` (`ChartOutput`), `SelectableChart.tsx`, `ViewProfile.tsx` (`maxHeight`), `RunDetail.tsx`
- `.claude/workflow/features/analysis-ui-polish/brief.md`, decision 5

## Requirement

The chart plot draws at one CSS pixel per drawing unit instead of scaling its viewBox to the container:

- The plot measures its container's width (a `ResizeObserver` with the first measure from the layout; in an environment without layout, such as tests, it falls back to the recipe's width) and draws the SVG with `width` = the measured width, `height` = the recipe's height, `viewBox="0 0 <width> <height>"`. The geometry's fixed parts (left and right margins, y-label x, x-label baseline, grid top and bottom) keep their unit values; the data area and the grid stretch to the measured width. Axis text stays 10px, value text 11px, as the recipes say; nothing in `chart.tsx` (legend, tooltip, titles) changes size.
- A measured width below the recipe's width is honoured the same way (the chart gets narrower, labels do not shrink); a tooltip or Ask control that reads positions in viewBox units keeps working because units are now pixels.
- `maxHeight` keeps its meaning (a cap on the drawn height); with units equal to pixels the letterboxing logic becomes a plain cap. Consumers do not change.
- The fidelity fixtures draw at their recipe widths and must still pixel-match the design-system previews; the story gains an example at a wide container ("Chart in a 1000px column") that shows the labels unchanged.
- Tests in `chart.test.tsx`: `draws at the measured width with the recipe height` (stub the measure to 1000: the SVG has `width="1000"`, `height="200"` and `viewBox="0 0 1000 200"`), `axis labels keep their font size at any width`, `falls back to the recipe width without layout`.
- `packages/ui/README.md` chart section says the rule in one sentence.

## Acceptance

1. On the Document with a finished run the chart's SVG `width` attribute equals its container's width (±1px), its `height` is `200`, the viewBox width equals the SVG width, and an axis text's computed font size is `10px`; the value above the last point is `11px`.
2. The same holds in the Editor's chart block detail and in a run's detail.
3. Resizing the window to 1100px wide changes the SVG width to the new container width and leaves the font sizes unchanged.
4. `pnpm --filter @helios/ui check`, `test`, `build` and `fidelity -- --all` are green (fidelity failures limited to those failing on `main` before the ticket); `pnpm --filter @titration/web check` and `test` are green.

## Constraints

- No new dependency: `ResizeObserver` is native; d3-scale stays the geometry engine.
- Tokens only; light and dark.
- The `ChartSpec` schema and `schemas/chart-spec.v1.json` do not change (the check would fail otherwise).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- New chart kinds (issue #97), chart data rules (pending row 158).
- Consumers: no `apps/web` change is expected; if one is unavoidable, state why in the report.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green; `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
