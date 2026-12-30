# Ticket 01 · Pages of the earlier design show a chart's rows as a table

Feature: `analysis-page-craft` · Epic: `09-chart-catalog-removal` · Size: M · Depends on: `08-sources-charts/01-sources-own-charts`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `.agents/skills/ui/SKILL.md`, `docs/design/05-pending.md` row 252 (the earlier design's pages are reachable by address only and are to be removed)
- `apps/web/src/pages/analyses/BlockOutputView.tsx` (lines 27, 175), `block-verdict.ts`, `blocks.ts`, `RunDetail.tsx`, `apps/web/src/shell/codeSuggest.ts` (`chartGroups`), `apps/web/src/pages/reports/PlacedFromTheRun.tsx` (lines 16, 84; `splitChart`, `RowsTable`), `report-format.ts`
- `packages/ui/src/components/` stories and fixtures that use `ChartFromSpec` or `ChartTitle`: `block`, `proposal`, `figure`, `freshness`, `selection-ask`, `benchmark-table`

## Requirement

No file outside `packages/ui/src/components/chart/` uses `ChartFromSpec`, `parseChartSpec`, `validateChartData` or a chart spec type. Where a page of the earlier design drew a chart (a chart block's output, a run's chart, a chart placed in a report), it shows the chart's title and its rows as the table those pages already have. The code suggestions for a chart block's JSON go. Stories and fixtures of other components show a table or one of the library's own chart components of `08-sources-charts/01`. A file named here that no longer exists after merging `origin/main` is out of the ticket.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `git grep -l -E 'ChartFromSpec|parseChartSpec|validateChartData' -- apps packages/ui/src ':!packages/ui/src/components/chart'` lists nothing.
2. Opening an analysis of the earlier design with a chart block by its address shows the block's title and a table of its rows, and no error.
3. A report of the earlier design with a placed chart shows the table of its rows.
4. `pnpm check`, `pnpm test` and the Storybook build of `packages/ui` and `apps/web` pass.

## Constraints

- No redesign of the earlier pages: the smallest change that keeps them from breaking.
- Do not touch a file another session deleted or is deleting (AGENTS.md rule 18): merge first, then look.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Deleting the earlier design's pages or the Block model.
- The chart folder itself (ticket 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
