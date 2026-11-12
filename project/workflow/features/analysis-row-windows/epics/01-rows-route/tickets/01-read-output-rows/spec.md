# Ticket 01 · Read a window of an output's rows

Feature: `analysis-row-windows` · Epic: `01-rows-route` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-row-windows/brief.md` (decisions 8, 9, 10)
- `docs/decisions/0014-titration-service.md` (points 2, 8), `0015-openapi-contract-titration-web.md`, `0019-analysis-runs-execution.md` (point 3)
- `services/titration/README.md`: "Runs list, download and Re-run", "Query blocks" (options table), "Contract"
- `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs` (the `DownloadOutput` route and `RunFilterOf`, the only query-parameter validation in the service)
- `services/titration/Titration.Application/Analyses/Runs/` (`DownloadOutputHandler.cs`, `OutputCsv.cs`, `RunPresenter.cs`, `IRunReader.cs`), `Titration.Application/Analyses/OutputPayload.cs`
- `services/titration/Titration.Infrastructure/Analyses/Runs/NpgsqlRunReader.cs`, `AnalysisRunsOptions.cs`
- `services/titration/Titration.Tests/Analyses/` (`RunsRoundTrip.cs`, `InMemoryRuns.cs`, `AnalysesOpenApiTests.cs`)

## Requirement

A new query, `ReadOutputRows`, served at `GET /analyses/{id}/runs/{runId}/outputs/{name}/rows?offset=&limit=`. It answers a window of the rows of a stored table output of that run:

```json
{ "offset": 200, "rows": [[...], [...]], "storedRows": 5000 }
```

- `rows` are the stored rows from index `offset` (0-based), at most `limit` of them, in stored order, each row as it is stored. `storedRows` is how many rows the stored table holds.
- `offset` is optional, default 0, an integer of 0 or more. `limit` is optional, default the configured window, an integer from 1 to the configured window. Anything else is a validation error (400) in the service's error shape, raised the way `RunFilterOf` does.
- An `offset` at or past `storedRows` answers 200 with `rows: []`.
- The analysis, the run, the Organization and the output name are resolved exactly as the CSV download resolves them: the same not-found codes and statuses for an unknown analysis, an unknown run, a run of another analysis, an unknown output name, another Organization, and an output that is not a table.
- New typed option `AnalysisRuns__RowWindowRows`: default 500, valid 50 to 5000, validated at start like `MaxOutputRows`, documented in the options table of `services/titration/README.md`.
- The window is read in the database: `IRunReader` gains one method that returns the window and the stored row count for one output, and the PostgreSQL reader slices the jsonb payload in SQL. The route never loads the whole payload into the service.
- The route appears in the OpenAPI document with operation id `ReadOutputRows` and a named response schema `OutputRows`.
- One structured log line per read: analysis id, run id, output name, offset, limit, rows returned. No cell values.

## Acceptance

1. Given a run with a table output of 5,000 rows, `?offset=200&limit=200` answers 200 with `offset` 200, `storedRows` 5000 and exactly rows 201 to 400 of the stored table, in order.
2. With no query parameters the answer starts at 0 and holds 500 rows (the default window); `storedRows` is 5000.
3. `?offset=4900&limit=500` answers 100 rows; `?offset=5000` and `?offset=999999` answer 200 with no rows.
4. `limit=0`, `limit=501`, `limit=abc`, `offset=-1` and `offset=abc` each answer 400 with a body holding `code`, `message` and `correlationId`.
5. An unknown output name, an unknown run and an unknown analysis answer the same status and `code` as the CSV download route for the same address.
6. `GET /openapi/v1.json` contains the operation id `ReadOutputRows` and the schema `OutputRows`.
7. Starting the service with `AnalysisRuns__RowWindowRows=10` fails at start with a message that names the option and its range (covered by a test).

## Constraints

- Nothing existing changes shape: `GET /analyses/{id}`, `GET /analyses/{id}/runs/{runId}` and the CSV route answer exactly as before this ticket.
- CQRS: one handler for the query, validation at the edge, `CancellationToken` through every I/O call, records for DTOs (backend skill).
- Scoped to the Organization of the request; no cell values, no query strings in logs (README "Contract").
- Schema names carry no `Dto` suffix; nothing generated is committed (`openapi/titration.json` is git-ignored).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Trimming the rows carried by the analysis or the run (ticket `03-tables-load-on-scroll/01-first-window-in-documents`).
- `truncated` or any completeness field (ticket `02-cut-tables/01-detect-and-flag`).
- Any web or MCP change.

## Definition of done

- Handler tests with the in-memory reader and endpoint tests with `WebApplicationFactory` cover acceptance 1 to 7; the PostgreSQL reader's window has a test against the test database.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- `services/titration/README.md` describes the route beside the CSV download and lists the option.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
