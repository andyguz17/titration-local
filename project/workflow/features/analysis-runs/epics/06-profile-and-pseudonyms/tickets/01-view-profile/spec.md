# Ticket 01 · The view profile

Feature: `analysis-runs` · Epic: `06-profile-and-pseudonyms` · Size: M · Depends on: `05-schedule-and-home/02-home-reads-runs`

## Read first

- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 6
- `docs/design/mockups/analysis/Workbook-Editor-Data.dc.html` (the labels: "For your parameters", the tiles, the bars, "What stands out", "Columns · 9 · how full, and the most common value", the table headers)
- `docs/modules/02-analysis/analysis-runs/brief.md` (S7)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decision 11 and the Contract section; `docs/design/05-pending.md` row 99
- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/backend/SKILL.md`, `.agents/skills/ui/SKILL.md`
- `services/titration/Titration.Application/Analyses/Data/IAnalysisDataSource.cs`, the query block executor's "parameter filter" (ticket 02/03) and the period column rule (02/05)
- `apps/web/src/pages/analyses/ViewDetail.tsx`, `DataSegment.tsx`, `apps/web/src/stores/analyses.ts`
- `packages/ui/src/components/stat/`, `chart/bar-chart.tsx`, `sparkline/`, `table/` ; the artboard's weekly bars are a small bar chart with a hover value

## Requirement

- Query `GetViewProfile` (`GET /analyses/{id}/views/{name}/profile`): computed in HFS through `IAnalysisDataSource.RunSql` with the analysis's parameters and the parameter filter on the view's period column (the first `timestamp` or `date` column; a view without one is profiled without the period and says so): `{ periodColumn, rows, weeks, weekly: [{ week: "W1", start, rows }], standsOut: "<X.Y>% of rows have no <column>" | null (the column with the lowest fill when below 100%), columns: [{ name, type, meaning, filledPercent, mostCommon: { value, percent } | null }] }`. One statement per aggregate (counts, per-week counts, per-column fill, per-column mode with a `group by … order by count(*) desc limit 1`), all single SELECTs; the whole profile is bounded by one deadline (the `Hfs` timeout) and answers 503 `hfs_unavailable` or 404 `view_not_found` like the views endpoints. Percentages with one decimal.
- Web: the profile section above the columns table in `ViewDetail`, as drawn: the heading "For your parameters" with the period and "all service lines" or the service line name; two stat tiles Rows and Weeks; the weekly bar chart (`BarChart` from `@helios/ui/charts`, one bar per week, hover "W9 · 240"); the "What stands out:" line when present; the columns table headed "Columns · N · how full, and the most common value" with Column, Meaning, Filled, Most common (value and "16%" style share) and the Break down by this button in each row (disabled with no hint until ticket 02 wires it: build it as an icon button that ticket 02 enables). Loading skeleton for the profile only; unavailable and error states as the Data segment already has. The sample rows table stays below.
- Not built: Discharges, Tests, the holiday mark (pending row 99).

## Acceptance

1. Given the TPAD data, when `GET /analyses/tests-pending-at-discharge/views/v_pending_at_discharge/profile`, then `periodColumn` `discharge_ts`, `rows` between 2,500 and 5,000, `weeks` 13 or 14, `weekly` with that many entries whose `rows` sum to `rows`, `standsOut` naming `hours_to_result` with a percentage, nine `columns` each with `filledPercent` and `mostCommon` (null allowed for unique columns such as `order_id`).
2. Given the view `test_catalog` (no period column), then `periodColumn` null, `rows` the whole view, `weeks` 0, `weekly` empty.
3. Given the page, then the profile renders as acceptance 1 describes with the tiles, the bars with hover values, the line and the table; `service_line`'s most common value is a service line name with a share.
4. Given HFS stopped, then the profile shows the unavailable notice of the Data segment.
5. Given the page tests, then loading, loaded and the no-period variant render from a mocked store.

## Constraints

- No TPAD-specific logic in the service or the web; the period column rule is the general one.
- Only `@helios/ui`; charts from `@helios/ui/charts`; tabular figures; tokens.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Break down by this behaviour (02); pseudonyms (03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: handler tests with an in-memory data source (shapes, stands-out rule, no-period view), one integration test against HFS; page tests.
- `pnpm --filter @titration/titration check`, `test`, `pnpm --filter @titration/web check`, `test` are green; the ui skill greps find nothing.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
