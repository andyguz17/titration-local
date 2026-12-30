# Ticket 02 · The service no longer carries the chart spec and its rules

Feature: `analysis-page-craft` · Epic: `09-chart-catalog-removal` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `.agents/skills/backend/SKILL.md`, `services/titration/README.md`
- `services/titration/Titration.Application/Analyses/Runs/Execution/` (`ChartCatalog.cs`, `ChartSpecs.cs`, `ChartDataRules.cs`, `ChartDataRules.Shapes.cs`, `ChartKindWording.cs`, `ChartBlockExecutor.cs`, `ComputeBlockExecutor.cs`), `Titration.Infrastructure/.../JsonChartSpecSchema.cs`, the two `ServiceCollectionExtensions`, `Code/DiagnoseCode/ChartResourceProblems.cs`, `Domain/Analyses/BlockDefaults.cs`
- The `.csproj` files that embed `packages/ui/schemas/chart-catalog.v1.json`, `chart-spec.v1.json`, `chart-data-cases.v1.json`; `Titration.Tests/Analyses/ChartDataCasesTests.cs`, `ChartBlockExecutorTests`, `TryBlockHandlerTests`, `ComputeBlockExecutorTests`, `AnalysesOpenApiTests`; `services/titration/openapi/titration.json`
- `services/mcp/Titration/AnalysisReading.cs` (lines 54-63) and its tests

## Requirement

Titration no longer embeds or reads the chart catalog, the chart spec schema or the chart data cases, and has no chart rules or kind wording. While the Block model still exists, a chart block is executed as its rows passed through, with the title it carries, and its stored output keeps the fields the earlier pages read to show a table. The OpenAPI document and the mcp service's reading of results follow. Code that no longer exists after merging `origin/main` is out of the ticket.

## Acceptance

Observable statements; the validator checks them from the outside.

1. No file under `services/` references `chart-catalog.v1.json`, `chart-spec.v1.json` or `chart-data-cases.v1.json`.
2. `git grep -l -E 'ChartDataRules|ChartCatalog|ChartKindWording|JsonChartSpecSchema' -- services` lists nothing.
3. Running a chart block of the earlier design ends `ok` with its rows.
4. `pnpm --filter @titration/titration test` and `pnpm --filter @titration/mcp test` pass; `services/titration/openapi/titration.json` is regenerated and its check passes.

## Constraints

- No migration is edited or added for stored data: every deploy starts empty; existing migration files stay as history.
- Organization scope and logging rules unchanged.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Deleting the Block model, its tables or its runs.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
