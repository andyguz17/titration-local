# Ticket 01 · Try endpoint

Feature: `assistant-reliability` · Epic: `03-try-block` · Size: L · Depends on: `01-chart-rules-in-run/02-chart-data-rules-in-the-run`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 11, 12, 13, 15)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0019-analysis-runs-execution.md`, `docs/decisions/0005-cqrs-and-clean-boundaries.md`
- `services/titration/README.md`, sections "Analysis runs", "Runs", "Query blocks", "Compute blocks", "Chart blocks"
- `services/titration/Titration.Application/Analyses/Runs/RunBlockCommand.cs`, `RunBlockHandler.cs`, `RunLauncher.cs` ("runs one block against the latest finished outputs of the others")
- `services/titration/Titration.Application/Analyses/Runs/Execution/RunExecutor.cs`, `IBlockExecutor.cs`, `SqlBlockExecutor.cs`, `ComputeBlockExecutor.cs`, `ChartBlockExecutor.cs`, `EarlierOutputs.cs`
- `services/titration/Titration.Application/Analyses/Runs/RunDto.cs` (`RunBlockDto`, `RunOutputDto`), `RunPresenter.cs`
- `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs` (`StartBlockRun`, request records, errors)
- `services/titration/Titration.Tests/Analyses/RunCommandsHandlerTests.cs`, `RunEndpointTests.cs`, `InMemoryRuns.cs`, `InMemoryDataSource.cs`
- `apphost/README.md`, section "Try-it execution" (the transforms' try, for the vocabulary only)

## Requirement

`POST /analyses/{id}/blocks/try` executes one block's code the way a run of that block would and answers the outcome, persisting nothing.

Request: `{ "type": "query" | "compute" | "chart" | "measure", "code": string, "afterBlockId"?: string }`. The block is executed as if it sat after `afterBlockId` (or last when absent) with the analysis's parameters, against the outputs of the analysis's latest finished run for the blocks before it: a query runs its SELECT on the data source with the bound parameters; a compute runs in the runtime with the earlier outputs as inputs; a chart is built from those outputs with the data rules of epic 01; a measure as a run makes it. The same executors run; no second execution path.

Response 200: `{ "status": "ok" | "failed", "reason"?: string, "outputs"?: [ { "name", "kind", "title", "columns"?: [string], "rows"?: number, "sample"?: [ [cell] ] (first 20 rows), "measures"?: [ { "name", "value", "unit" } ], "chart"?: { "drawn": true } } ], "durationMs": number }`. A failure carries the same `reason` a run would store, data-rule reasons included. The try never writes: no run row, no block result, no change of the analysis, nothing in Runs; the analysis is not required to be writable (a read-only one can be tried).

Errors: 400 `invalid_body` for a missing or unknown `type`, an empty `code`, an `afterBlockId` the analysis does not have; 404 `analysis_not_found`; 409 `no_run_yet` when the analysis has no finished run and the block needs earlier outputs (a chart or a compute with inputs); 503 as the run endpoints do when the data source or the runtime does not answer. The try is bounded by the same timeout as a block run; a timeout answers 200 `failed` with the run's timeout reason.

Permission: the one `StartBlockRun` needs. Idempotency: none (nothing changes). Logging: one `analysis.block_try` line with the Organization, the analysis id, `type`, `outcome`, `durationMs`; never code, rows or reasons. The README gets a "Try a block" paragraph under "Analysis runs" with the request, response, errors and the fact that nothing is recorded. OpenAPI carries the operation `TryBlock`.

## Acceptance

1. Given an analysis with a finished run, when `POST /analyses/{id}/blocks/try` is sent with `{"type":"query","code":"select 1 as one"}`, then 200 `status` `ok`, one output with `columns` `["one"]`, `rows` 1 and a `sample` of one row, and `GET /analyses/{id}/runs` lists the same count as before.
2. Given a latest run whose output `dup` repeats an id, when a bar chart on `dup` is tried, then 200 `status` `failed` with `reason` starting `Chart data cannot be drawn`; no new run.
3. Given a query with a syntax error, then 200 `failed` with the data source's reason, as a run would store it.
4. Given a compute block `output("t", inputs["dup"])` with `dup` in the latest run, then 200 `ok` with an output `t` and its rows.
5. Given an analysis with no finished run, when a chart is tried, then 409 `no_run_yet`; when a query is tried, then 200 with its outcome.
6. Given `type` `commentary` or missing, then 400 `invalid_body` naming the field.
7. Given a deprecated (read-only) analysis, then a try still answers 200.
8. Given `GET /openapi/v1.json`, then it contains `TryBlock`.
9. Given `pnpm --filter @titration/titration test`, then tests cover 1 to 7 at handler and endpoint level and the suite is green.

## Constraints

- CQRS: a `TryBlockCommand` and handler in `Titration.Application/Analyses/Runs/`, reusing the executors and the data source seam; nothing in the API layer beyond mapping.
- The run tables are not touched: no `INSERT`, not even a row deleted afterwards.
- The sample is cut at 20 rows and the row cells are the run's JSON cells; no PHI concern beyond what runs already expose (de-identified data).
- Vocabulary: "try" in code and docs, never "dry run" or "preview" (the product already uses Try it for transforms).

## Out of scope

- The MCP tool (ticket 02) and the author's behaviour (ticket 03).
- Trying a block against outputs that are not in a finished run (the page's unsaved code of other blocks).
- Any page change.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
