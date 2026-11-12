# Ticket 01 · Editor, Document and run detail draw every kind

Feature: `analysis-chart-kinds` · Epic: `05-editor-draws-and-selects` · Size: M · Depends on: `03-adapter-and-gallery/04-retire-svg-charts`, `04-run-validates/02-sample-analysis`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-chart-kinds/brief.md` (sections "Decisions from the briefing" and "Chart catalog"; it is the contract of this feature)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md` (l.41–45, l.93 compose the library as it is)
- `docs/design/modules/02-analysis/brief.md` (points 4–5, l.97 selection, the 2026-11-10 Decision log row)
- `apps/web/README.md` (l.15–19)
- `apps/web/src/pages/analyses/` (`BlockOutputView.tsx` l.86–115, `blocks.ts` l.147 `splitChart`, `block-verdict.ts`, `RunDetail.tsx`, `AnalysisDocument.tsx`, `SelectableChart.tsx`) and their tests (`AnalysisBlocks.test.tsx`, `AnalysisChartSelection.test.tsx`, `AnalysisClientTools.test.tsx`)

## Requirement

Every place of the web that shows a chart output draws the fifteen kinds through `ChartFromSpec`: the block output in the Editor, the Document, the run detail and the output with source.

- The rows the service inlines for a chart reach the renderer for every shape (today `splitChart` takes them from `series[i].data`; shapes without `series` rows, such as points, box plot or heatmap, must arrive too).
- States are the existing ones, unchanged in copy: a chart drawn; "Edited by you · not run yet" with the last-run chart dimmed; a failed block with its verdict ("This chart could not be drawn", "This chart's data could not be drawn" and the run's reasons).
- A chart takes the width of its block and keeps a readable height on a 1280 px and a 390 px wide window (the page is responsive since PR #155).
- Light and dark follow the app's theme switch.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given "Chart kinds sample" with a finished run, when its Editor is opened, then each of the seven chart blocks shows an `svg` wider than 300 px and the page has no text "could not be drawn".
2. Given the same analysis, when the Document is opened, then it shows seven charts.
3. Given the run detail of that run, when the output of "Stay length by unit" is opened, then a chart is drawn.
4. Given a 390 px wide window, when the Editor is opened, then no chart is wider than the window.
5. `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` exit 0.

## Constraints

- The web composes `@helios/ui` as it is; a gap is fixed in `packages/ui`, never with markup in the app (ui skill l.42). The web never imports `echarts`.
- No new copy, no picker, no form for chart kinds.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Selection of marks (ticket 02).
- Report figures beyond what already renders through the same component.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test` and, when `packages/ui` changed, `pnpm --filter @helios/ui check` and `test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
