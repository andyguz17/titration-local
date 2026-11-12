# Ticket 01 · Run data rules by shape

Feature: `analysis-chart-kinds` · Epic: `04-run-validates` · Size: M · Depends on: `02-catalog-and-spec/02-data-rules-by-shape`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-chart-kinds/brief.md` (sections "Decisions from the briefing" and "Chart catalog"; it is the contract of this feature)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md` (l.12–18, l.25 errors, l.40 tests)
- `services/titration/README.md` (l.10–15 commands, l.237 chart section)
- `services/titration/Titration.Application/Analyses/Runs/Execution/ChartDataRules.cs`, `ChartSpecs.cs`, `ChartBlockExecutor.cs`, `ComputeBlockExecutor.cs` (l.154–172)
- `services/titration/Titration.Infrastructure/Analyses/Runs/JsonChartSpecSchema.cs`, `Titration.Infrastructure.csproj` l.16 (embedded schema)
- `services/titration/Titration.Tests/Analyses/ChartDataCasesTests.cs`, `ChartBlockExecutorTests.cs`, `TpadRunIntegrationTests.cs` l.69–78
- `packages/ui/schemas/chart-data-cases.v1.json`, `chart-catalog.v1.json`, `chart-spec.v1.json`

## Requirement

The run applies the same data rules as the library, per shape of data, for the fifteen kinds.

- `ChartDataRules` is organised by shape (series, points, distribution, matrix, steps, control); the string checks on `line`, `bar` and `stacked-bar` go away. The shape of a kind is read from the embedded `chart-catalog.v1.json`, so a new kind of an existing shape needs no C# change.
- Every case of `packages/ui/schemas/chart-data-cases.v1.json` gives the same issues in the run as in the library (the existing test reads the file).
- Outcomes are unchanged: an invalid spec fails the block with `Chart spec is not valid…`; data that breaks a rule fails it with `Chart data cannot be drawn: <issue>; <issue>`; a chart produced by a Compute block (`spec` in its output) goes through the same rules.
- `pie` stays an unknown kind and keeps failing as it does today.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the worktree, when `pnpm --filter @titration/titration test` runs, then it exits 0, including `ChartDataCasesTests` over the full cases file.
2. Given the verbose result of the chart tests, then cases of the fifteen kinds ran (the cases file has them; none is skipped).
3. Given `services/titration`, then no C# source compares a chart kind with the literals `"line"`, `"bar"` or `"stacked-bar"` inside `ChartDataRules.cs`.
4. Given the logs of a failed chart block in a test run, then they carry the analysis, run and block ids and no row values.

## Constraints

- Validation at the edge, CQRS and feature folders as the workspace has them (rule 11). Errors keep their stable wording (backend skill l.25).
- No ECharts vocabulary in the service.
- Logs: ids only, never dataset rows (rule 12).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The sample analysis and seed changes (ticket 02).
- The OpenAPI type of `ChartSpec` stays an open object.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
