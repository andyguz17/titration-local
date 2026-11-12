# Ticket 02 · Chart data rules in the run

Feature: `assistant-reliability` · Epic: `01-chart-rules-in-run` · Size: M · Depends on: `01-chart-rules-in-run/01-shared-chart-data-cases`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 11, 12, 13, 15)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0019-analysis-runs-execution.md`
- `services/titration/README.md`, sections "Chart blocks" and "Compute blocks"
- `services/titration/Titration.Application/Analyses/Runs/Execution/ChartSpecs.cs` (`Build`, `DataProblems`, `NotValid`, `MaxProblems`)
- `services/titration/Titration.Application/Analyses/Runs/Execution/ChartBlockExecutor.cs` and `ComputeBlockExecutor.cs` (where a compute output of kind chart is built)
- `services/titration/Titration.Infrastructure/Analyses/Runs/JsonChartSpecSchema.cs` and `Titration.Infrastructure.csproj` (how `packages/ui/schemas/chart-spec.v1.json` is embedded)
- `services/titration/Titration.Tests/Analyses/ChartBlockExecutorTests.cs`, `ComputeBlockExecutorTests.cs`
- `packages/ui/schemas/chart-data-cases.v1.json` (ticket 01) and `packages/ui/src/components/chart/chart-spec.ts` (`validateChartData`, the reference)
- `apps/web/src/pages/analyses/BlockFailureNotice.tsx` (how a failure reason is shown)

## Requirement

When a run builds a chart, from a chart block or from a compute block that outputs a chart, it checks the chart's data with the same rules the page applies before drawing, and a chart whose data breaks a rule fails its block. The failure reason is `Chart data cannot be drawn` followed by the issues, each as `<path>: <message>` with the exact path and message the shared cases define, at most `MaxProblems` of them, so the person reads in the Editor the words the page showed before. Schema problems keep today's reason `Chart spec is not valid`.

The rules are the ones the shared cases file proves: dataset exists; row and mark budgets; each row is an object; categories and ids are bounded text or finite numbers; ids are unique; series values are finite numbers or null; absolute limit; rate ranges in percent and as a fraction; bars at zero or more; explicit domain for lines and for stacked totals; references, annotations and ticks resolve. The C# tests read `packages/ui/schemas/chart-data-cases.v1.json`, embedded the way the schema is, and run every case through the builder: a case with issues fails with exactly those issues in that order, cut at `MaxProblems`; a case without issues builds a chart output.

A block that fails this way stops the run as any failed block does; later blocks are "Not run" (pending row 105). The run log line for the block carries ids and the count of issues, never the data.

The README section "Chart blocks" says that the run applies the page's data rules, names the cases file as the contract, and says a new rule is added there first.

## Acceptance

1. Given an analysis with a query whose output `dup` holds two rows with the same `k` and a bar chart on `dup` with `x.field` `k` and a series on `v`, when the analysis runs, then the chart block's status is `failed` and its reason starts with `Chart data cannot be drawn` and contains `rows[1].k: Row id "a" repeats`.
2. Given the same analysis with the query returning `a` and `b`, when it runs, then the chart block is ok and has a chart output.
3. Given a compute block that calls `output("c", {"spec": ...})` with a spec whose dataset repeats an id, when it runs, then the compute block fails with the same reason as in 1.
4. Given a spec with an unknown key, when it runs, then the reason is still `Chart spec is not valid` (unchanged).
5. Given `pnpm --filter @titration/titration test`, then a test reads the embedded cases file and passes for every case, and the suite is green.
6. Given a case in the file edited to expect a wrong message, when the C# tests run, then the test fails naming the case.

## Constraints

- The cases file is embedded from `packages/ui/schemas/`, not copied into the .NET tree (AGENTS.md rule 3); follow `Titration.Infrastructure.csproj` for the schema.
- The messages and paths are the file's, character for character; the reason prefix `Chart data cannot be drawn` is new and the only new wording.
- `MaxProblems` stays 5; the page's `MAX_ISSUES` is not changed.
- Run tables and DTOs do not change shape: the failure travels in the existing block failure reason.
- Logs: ids and counts only; never a row, a value or the spec.

## Out of scope

- Changing the TypeScript validator or the cases (ticket 01 owns the file; a missing case is reported, not added silently).
- The page tools (epic 02).
- The try endpoint (epic 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
