# Ticket 05 · Compute, chart and measure blocks

Feature: `analysis-runs` · Epic: `02-run-engine` · Size: L · Depends on: `02-run-engine/03-query-blocks`, `02-run-engine/04-analysis-compute-runtime`

## Read first

- `docs/modules/02-analysis/analysis-runs/brief.md` (Scope: compute with `output()`, chart from its spec, measure; S5)
- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 5 (`output(name, table, title=…)`, several outputs, charts as a spec)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decisions 5, 12 and the Contract section
- `docs/decisions/0012-ui-component-library.md` (`ChartSpec`: validated, versioned JSON; no generated code), `0019-analysis-runs-execution.md`
- `AGENTS.md` (rules 1, 2, 3, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/titration/Titration.Application/Analyses/Compute/` (ticket 04), `Analyses/Runs/` (`IBlockExecutor`, `RunExecutor`), `Analyses/OutputPayload.cs` (chart payload `{spec, datasets}`; the reader inlines datasets into `series[].data`)
- `packages/ui/src/components/chart/chart-spec.ts` (`chartSpecJsonSchema`, bounds: 6 series, 2,000 rows, 10,000 points), `packages/ui/package.json`
- `services/titration/Titration.Infrastructure/Database/Migrations/005_northgate_sample.sql` (the seeded compute, chart and measure blocks of TPAD: b3, b4, b5, b6, b7, b9; their `source_output` names)

## Requirement

The remaining block types execute and the TPAD seed runs end to end:

- `ComputeBlockExecutor` (block types `compute` and `measure`): resolves what the code reads by scanning string literals in `ctx.read("…")` and `ctx.output("…")` (a name that is not a literal fails as `user-error` with `ctx.read needs a literal name`); each `ctx.read` name is an output of an earlier block in the run (latest `ok` outputs of this run, or, for a Run block, the latest finished outputs of the analysis) or else a view HFS lists, in which case the service fetches `select * from <view>` with the parameter filter of ticket 03 (`discharge_ts`-style period column: the view's first `timestamp` or `date` column; `service_line` when the view has that column) bounded by `AnalysisRuntime:MaxInputMiB`; calls `IAnalysisCompute.Execute` with the block's code, the parameters and those inputs; writes every `output()` as a run output with its kind (`table`, `measures`, `chart`; a `value` becomes a one-entry `measures`), its title (from `output(title=)`, else the name) and payload. A measure block's outputs are `measures`. `Busy` waits and retries the block every 2 seconds for up to the step deadline, then `Timed out`; `Indeterminate` fails the block with reason `Could not confirm the result` (no replay). The step deadline is `AnalysisRuntime:DeadlineSeconds`.
- `ChartBlockExecutor` (block type `chart`, language `json`): the block code is a `ChartSpec` v1 document whose `data.datasetId` names an output of an earlier block (`<output name>` or `<output name>.<column>` conventions as the seed uses); the service validates the spec against the JSON schema of `packages/ui` and the dataset's columns against the spec's fields, and writes one `chart` output `{ spec, datasets: { <datasetId>: rows } }`. Validation failure → `user-error` with the schema path in `details` and reason `Chart spec is not valid`.
- One schema, one place (rule 3): `packages/ui` writes `packages/ui/schemas/chart-spec.v1.json` from `chartSpecJsonSchema` through a script that `pnpm --filter @helios/ui build` runs and `pnpm --filter @helios/ui check` verifies is up to date (fails when stale); the service embeds that file by relative path (`<Content Include="../../../packages/ui/schemas/chart-spec.v1.json">`), never a copy.
- Migration `010_tpad_blocks_pandas.sql` rewrites the seeded TPAD code to the binding: b3 `summary` (measures: pending_rate, discharges, tests, median_hours, never_resulted and the others the seed listed, computed with pandas from `ctx.read("v_pending_at_discharge")` and `ctx.read("encounters")`), b4 `by_provider` (table by service line), b5 `tail` (bands of `hours_to_result` with a never-resulted band), b6 the chart spec over an output `trend` that b4 or a new line of b4 emits (one output per `output()` call; add `output("trend", …)` where the seed expects it), b7 `top_tests` (20 rows), b9 measures from `ctx.output("summary")`. The code must read naturally as an analyst's pandas, with the same output names the seed used, and must run green against the CLI's bundle.
- The run block records `row_count` (rows of the first table output or null), `elapsed_ms`, `details` = stderr tail when present.

## Acceptance

1. Given the TPAD data and the runtime image, when a run of `tests-pending-at-discharge` with all nine blocks executes (insert through SQL), then the run is `ok` within 3 minutes and the outputs are: b2 `pending` table; b3 `summary` measures with at least `pending_rate`, `discharges`, `tests`, `median_hours`; b4 `by_provider` table with one row per service line and `trend` table with one row per week; b5 `tail` table with 5 rows; b6 chart with `spec.kind` `line` and `datasets.trend` of 13 or 14 rows; b7 `top_tests` table with 20 rows; b9 measures with 4 entries each carrying a `unit`.
2. Given a compute block `output("a", 1); output("a", 2)`, then the block fails as a user error with reason mentioning a repeated output name.
3. Given a compute block that reads `ctx.read("nope")`, then reason `nope is not an output or a view`.
4. Given a chart block whose spec has `"kind": "pie"`, then reason `Chart spec is not valid` and details naming the path.
5. Given a compute block that prints 100,000 lines, then the block still ends (`ok` or `limit-exceeded`), `details` is at most the bounded tail, and the service log has no line of it.
6. Given `packages/ui/schemas/chart-spec.v1.json` edited by hand, then `pnpm --filter @helios/ui check` fails until it is regenerated.

## Constraints

- No generated code runs in the app or the service (ADR 0012): the service only validates and stores the spec.
- Inputs to compute are the parameter-filtered views or earlier outputs; never raw HFS resources.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Endpoints (06); pages (epic 03); the profile (epic 06).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: executor tests with in-memory compute and data source (input resolution, kinds, failure mapping, chart validation); the end-to-end run of the seed against HFS and the container in one integration test.
- `pnpm --filter @titration/titration check`, `test`, `pnpm --filter @helios/ui build`, `check` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
