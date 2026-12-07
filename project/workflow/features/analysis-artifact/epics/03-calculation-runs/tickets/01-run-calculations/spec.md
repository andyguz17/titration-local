# Ticket 01 · Ask for a calculation and read its result

Feature: `analysis-artifact` · Epic: `03-calculation-runs` · Size: L · Depends on: `02-analysis-model/02-write-calculation`

## Read first

- `docs/modules/02-analysis/analysis-artifact/brief.md` (the feature)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (the contracts of this ticket come from it)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `services/titration/README.md`
- `docs/decisions/0019-analysis-runs-execution.md`, `0014-titration-service.md`, `0011`
- `services/titration/Titration.Application/Analyses/Data/` (`IAnalysisDataSource`, `DataResult`), `Analyses/Runs/Execution/SqlBlockExecutor.cs` (how SQL is sent, parameters bound, rows and data date kept), `Titration.Domain/Analyses/Runs/RunReasons.cs`
- `Titration.Infrastructure/Analyses/Runs/` (`AnalysisRunWorker.cs`, `NpgsqlRunQueue.cs`: the claim, the lease and the sweep to copy), `AnalysisRunsOptions.cs`
- `Titration.Infrastructure/Database/Migrations/008_analysis_runs.sql` (why these tables are not reused: block ids, block types, one active run per analysis)

## Requirement

Use cases: **RequestCalculation**, **ReadCalculationResults**.

A request is a calculation of a page analysis with parameter values. It is stored with its result in a table of its own (a new migration), keyed so that the same calculation at the same `revision` with the same values is one request.

- `POST /analyses/{id}/calculations/{name}/results` with `{ parameters: { … } }` answers 200 with the request: `id`, `name`, `parameters`, `status` (`queued`, `running`, `ok`, `failed`), and once finished `rowCount`, `columns`, `rows` (the first window), `dataAsOf`, `finishedAt`, or `reason` and `details`. An identical request returns the stored one and runs nothing.
- `GET /analyses/{id}/calculation-results?ids=a,b,c` answers the requests named, in that order, in the same shape. This is what the app reads once a second.
- Parameter values are checked against what the calculation declares: every declared parameter is present, none is undeclared, and each value fits its type (`text`, `number`, `date` as an ISO date such as `2026-07-01`). Otherwise 422 `parameters_rejected` naming the parameter.

A worker executes queued requests, several at a time, with a claim and a lease like the run worker's; a request whose lease lapses fails with "Interrupted". SQL goes through `IAnalysisDataSource` with the values bound by name. A result keeps at most the rows the run options allow and says in `rowCount` how many there were. Failures use the wording that exists: "Data is not available", "Timed out after N s", "Failed: …".

When a calculation is rewritten its earlier results are no longer returned for new requests; when the analysis is deleted its requests go with it.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a SQL calculation `select count(*) as n from <view>`, when it is requested with `{}` and its result is read until the status is `ok` or `failed`, then the status is `ok` within 60 seconds, `rowCount` is 1, `rows[0].n` is a number, and `dataAsOf` is a time.
2. Given the same request again, then the answer carries the same `id` and `finishedAt` as before.
3. Given a calculation that declares `label` as `text` and selects `:label as label`, when requested with `{"label":"two"}`, then the row's `label` is `two`; with `{"label":"x'; drop table y; --"}`, then the row's `label` is that exact text.
4. Given that calculation requested with `{}`, with `{"label":"a","other":1}`, or a `date` parameter given `"tomorrow"`, then each answers 422 `parameters_rejected` naming the parameter.
5. Given two different parameter values, then the two requests have different ids and both results are kept.
6. Given `GET /analyses/{id}/calculation-results?ids=<a>,<b>`, then the two requests are returned in that order; an id of another analysis is not returned.
7. Given the calculation is rewritten with other SQL, when it is requested again with the earlier values, then a new request runs and returns the new result.
8. Given a request of another Organization's analysis, then the answer is not 200.

## Constraints

- The run tables of the workbook (`analysis_runs`, `analysis_run_blocks`, `analysis_run_outputs`) are not written or changed.
- Values are bound as parameters, never joined into the SQL text.
- Organization scoping on every read and write, guarded by a test.
- Limits and failure wording are the ones that exist; add no new sentence for a failure that already has one.
- Log request ids, the analysis id and the calculation name; never rows, values or code.
- One handler per use case; the worker is infrastructure.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Python calculations, `reads`, refresh, the cap on concurrent requests and reading more rows than the first window (`02-reads-refresh-and-limits`).
- A run of the whole analysis, History, Run again and the schedule (`analysis-runs-and-schedule`).
- Streaming a result.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
