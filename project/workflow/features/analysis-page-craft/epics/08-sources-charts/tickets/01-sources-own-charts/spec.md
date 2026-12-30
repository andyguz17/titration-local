# Ticket 01 · The Sources pages draw their charts without the chart catalog

Feature: `analysis-page-craft` · Epic: `08-sources-charts` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `.agents/skills/ui/SKILL.md` (lines 77-83 on charts), `docs/design/modules/` brief of Data › Sources and its artboards
- `apps/web/src/pages/sources/ManifestOverview.tsx` (around lines 35 and 445), `SourceOverview.tsx` (around lines 46 and 790): the specs built on the client and drawn with `ChartFromSpec` and `ChartFootnote`
- `packages/ui/src/components/chart/chart.tsx` (`ChartFrame`, `ChartTitle`, `ChartFootnote`), `components/sparkline/sparkline.tsx` (own SVG with `d3-scale` and `d3-shape`)

## Requirement

The charts of the Sources pages are drawn by own SVG components of `@helios/ui`, built on the library's frame parts and `d3-scale`/`d3-shape`, with the look they have today (theme tokens, six series at most, 1.5 px strokes). `ManifestOverview` and `SourceOverview` no longer import `ChartFromSpec` or build a chart spec. Each new component has a story and tests.

## Acceptance

Observable statements; the validator checks them from the outside.

1. No file under `apps/web/src/pages/sources/` imports `ChartFromSpec`, `parseChartSpec` or `@helios/ui/charts` spec types.
2. Each chart of a Source's overview and of a manifest's overview shows the same series, categories and values as before for the sample data.
3. Light and dark, and the loading, empty and error states of those sections, are unchanged.
4. The new components are in the Storybook gallery with a story each.

## Constraints

- These are product screens: the design system's data visualization rules apply in full (no gradients, no shadows on marks, six series).
- No new dependency; no hex in components.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Deleting the ECharts adapter or the chart spec (epic `09-chart-catalog-removal`).
- Hover or animation on these charts.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
