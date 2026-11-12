# Ticket 02 · Select a mark and ask about it

Feature: `analysis-chart-kinds` · Epic: `05-editor-draws-and-selects` · Size: M · Depends on: `05-editor-draws-and-selects/01-editor-document-run`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-chart-kinds/brief.md` (sections "Decisions from the briefing" and "Chart catalog"; it is the contract of this feature)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md` (l.41–45, l.93 compose the library as it is)
- `docs/design/modules/02-analysis/brief.md` (points 4–5, l.97 selection, the 2026-11-10 Decision log row)
- `apps/web/README.md` (l.15–19)
- `apps/web/src/pages/analyses/` (`BlockOutputView.tsx` l.86–115, `blocks.ts` l.147 `splitChart`, `block-verdict.ts`, `RunDetail.tsx`, `AnalysisDocument.tsx`, `SelectableChart.tsx`) and their tests (`AnalysisBlocks.test.tsx`, `AnalysisChartSelection.test.tsx`, `AnalysisClientTools.test.tsx`)
- `docs/modules/00-shell/assistant-selection-ask/brief.md` (l.12, l.70) and `docs/design/05-pending.md` rows 10 and 182
- `packages/ui/src/components/chart/echarts/` (where marks are drawn) and the `interaction` field of the spec

## Requirement

Selecting part of a chart and asking the Assistant about it works on every kind, with the behaviour the line chart has today.

- A mark is what the kind draws per row: a point (line, area, stacked-area, scatter, bubble, control), a bar or segment (bar, stacked-bar, horizontal-bar, bar-line, waterfall), a bin (histogram), a box (box-plot), a cell (heatmap), a step (funnel).
- Each mark can be reached with the pointer and with the keyboard and has an accessible name that contains its x label (for a heatmap cell, its x and its y label; for a bin, its start and end) and its value.
- Selecting a mark shows its value and a button whose name starts with "Ask about" followed by the mark's label and, where there is one, the series label. The button opens the Assistant with a chip of the mark, the heading "Ask about this point" and the starters "Explain this point", "Rows behind it", "Why it changed", "Annotate" — the existing copy, unchanged for every kind (pending row 182).
- What the Assistant receives about the selection keeps today's contract (dataset, row id, series, value); for a heatmap cell the row is the (x, y) pair's row.
- Selection is available only when the chart has a finished run, as today.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given "Chart kinds sample" with a finished run, when the mark `W05` of "Stays by week" is clicked, then a button whose name starts with "Ask about" and contains `W05` appears.
2. Given that button, when it is clicked, then the Assistant opens with a chip containing `W05`, the heading "Ask about this point" and the four starters.
3. Given "Admissions by weekday and hour", when the cell whose name contains `Mon` and `08` is clicked, then the "Ask about" button names `Mon` and `08`.
4. Given "Stay length by unit", "Discharge steps" and "Stay length distribution", when the marks `ICU`, `Discharge order` and the first bin are clicked, then each shows an "Ask about" button naming it.
5. Given the keyboard only, when focus moves into "Stays by week" and Enter is pressed on a mark, then the same button appears.
6. `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test`, `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` exit 0.

## Constraints

- ECharts events and types stay inside the adapter folder; `ChartFromSpec` exposes selection in the library's own terms and `apps/web` consumes that.
- No new copy (rule 10; row 182 is deferred). "Conversation" and "Assistant", never "chat" (rule 9).
- The selection sent to the Assistant carries ids and the aggregate value, nothing else.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Selecting a whole series, a range or several marks.
- Any change to the Assistant service.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test`, `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
