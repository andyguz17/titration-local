# Ticket 01 · The analysis and the run carry the first window of each table

Feature: `analysis-row-windows` · Epic: `03-tables-load-on-scroll` · Size: M · Depends on: `01-rows-route/01-read-output-rows`, `02-cut-tables/01-detect-and-flag`

## Read first

- `AGENTS.md` (rules 1, 2, 11, 12, 13)
- `.agents/skills/backend/SKILL.md` (line on contract changes: a change in every consumer)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-row-windows/brief.md` (decisions 1, 7, 9)
- `docs/decisions/0019-analysis-runs-execution.md` (point 3)
- `services/titration/Titration.Application/Analyses/AnalysisPresenter.cs` (the one place that builds `AnalysisDto`, used by about thirteen handlers), `AnalysisDto.cs`, `OutputPayload.cs`
- `services/titration/Titration.Application/Analyses/Runs/` (`RunPresenter.cs`, `RunDto.cs`, `GetRunHandler.cs`, `DownloadOutputHandler.cs`, `OutputCsv.cs`, `IRunReader.cs`)
- Readers that must keep the whole table: `Runs/Execution/EarlierOutputs.cs`, `ChartBlockExecutor.cs`, `ComputeInputs.cs`, `Runs/OutputCsv.cs`, `Code/DiagnoseCode/BlockResources.cs`, `Versions/PreparePublish/PublishCheckEvaluator.cs`
- `services/titration/Titration.Infrastructure/Analyses/Runs/NpgsqlRunReader.cs` (`LatestOutputs`, `LatestResults`, `Find`)
- `services/titration/Titration.Tests/Analyses/` (`AnalysisReadAndCreateEndpointTests.cs`, `RunsRoundTrip.cs`, `InMemoryRuns.cs`, `StoredAnalysisSample.cs`)
- Consumers to check (rule 2): `apps/web/src/pages/analyses/` (`BlockOutputView.tsx`, `RunDetail.tsx`, `analysis-run-tools.ts`, `blocks.ts`), `services/mcp/Titration/` (`RunTools.cs`, `LibraryTools.cs`, `AnalysisReading.cs`)

## Requirement

Every answer that presents an analysis (`AnalysisDto`, whatever handler returns it) and every answer that presents a run (`RunDto`) carries, for each table output, only its first window: at most `AnalysisRuns__RowWindowRows` rows in `rows`, with `columns`, `totalRows`, `storedRows`, `truncated` and `totalRowsKnown` unchanged from ticket `02-cut-tables/01-detect-and-flag`. The rest of the table is read through `ReadOutputRows`.

- The first window is read in the database: the reads behind `AnalysisPresenter` and `RunPresenter` ask for the sliced payload, they do not load whole tables into the service and trim them.
- Everything that works on the complete table keeps reading it: the CSV download (which goes through `RunPresenter` today), compute inputs, chart datasets, earlier outputs, code diagnosis and publish checks.
- Chart and measures outputs are not touched.
- The web and the MCP service keep compiling against the regenerated contract; where a consumer reads `rows.length` as the size of the table, it reads `storedRows` instead. The visible copy does not change in this ticket: the table foot still reads "N rows" and "showing the first M" under the same conditions as before, now from `totalRows` and `storedRows`.

## Acceptance

1. Given a run whose block 2 table holds 5,000 rows, `GET /analyses/{id}` answers that table with 500 rows in `rows`, `storedRows` 5000 and `totalRows` 5000; `GET /analyses/{id}/runs/{runId}` answers the same table in its payload with 500 rows and the same counts.
2. The response to an edit of the analysis (for example `PUT /analyses/{id}/parameters`) carries the same first window, not the whole table.
3. The CSV download of that output still has 5,000 rows after the header.
4. A run launched after this ticket in which a compute or chart block reads that table still ends `ok` with the same results as before (the conformance tests stay green).
5. A table of 7 rows answers its 7 rows and `storedRows` 7.
6. In the web, the Editor, the Document and Runs detail still draw that table; its foot reads "5,000 rows" with no "showing the first" (tests).

## Constraints

- `rows` never holds more than the configured window in an `AnalysisDto` or a `RunDto`; no other field changes meaning.
- One presenter each: no handler trims rows by itself.
- No new option: the window is `AnalysisRuns__RowWindowRows`.
- Organization scoping of the reads is unchanged.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Loading further windows in the web (tickets 03 and 04 of this epic): after this ticket a long table shows only its first 500 rows in the browser until ticket 04.
- Shaping tables for the model (ticket `04-assistant-reads-structure/01-mcp-table-sample`).
- New copy.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; the tests named in "Read first" that pinned whole tables are updated to the window where that is what they now assert, and the CSV, compute and chart tests still assert whole tables.
- `pnpm --filter @titration/titration check`, `pnpm --filter @titration/titration test`, `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test` are green; `services/mcp` builds and its tests are green.
- `services/titration/README.md` says what the analysis and the run carry.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
