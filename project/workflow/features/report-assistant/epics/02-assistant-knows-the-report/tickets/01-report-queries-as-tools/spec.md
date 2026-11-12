# Ticket 01 · The Report queries as read-only tools

Feature: `report-assistant` · Epic: `02-assistant-knows-the-report` · Size: M · Depends on: none

## Read first

- `docs/modules/03-report/report-assistant/brief.md` (the feature brief; its decisions bind this ticket)
- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 15)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0020-*.md` (D4 typed tools, D5 the MCP is a thin gateway), `docs/decisions/0005-*.md`
- `services/mcp/README.md` (how tools are added, the Tools table), `services/mcp/Titration/RunTools.cs` and `LibraryTools.cs` (the shape to follow), `services/mcp/Titration/TitrationClient.cs`, `services/mcp/Results/ToolResult.cs`
- `services/titration/Titration.Api/Reports/ReportsEndpoints.cs` (operations `ListReports`, `GetReport`, `ListRunOutputs`), `services/titration/Titration.Application/Reports/ReportDtos.cs`, `ReportSourceDtos.cs`
- `services/mcp/Titration.Mcp.Tests/` (`McpHost.cs`, `RunsViewsVersionsToolTests.cs`)

## Requirement

The Assistant can read what the Report pages read. `services/mcp` exposes three read-only tools over the existing queries of `services/titration`, one static class for the Report area that only delegates: `titration_list_reports` (the library), `titration_get_report` (a report with its sections, their text and what they place) and `titration_list_report_run_outputs` (what a run of an analysis offers a report: numbers with value, tables with their row count, figures). Each result carries the line, the data, the sources (analysis, version, run, data as of, when the query gives them) and the link to the page, as the other tools do. The rows of a table are read with the run tool that already exists.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `GET /capabilities` of the assistant lists `titration_list_reports`, `titration_get_report` and `titration_list_report_run_outputs`, each with `readOnly` true.
2. Calling `titration_get_report` for an existing report returns its title and its sections; for an unknown id it returns the error line the other tools return for a missing thing, without throwing.
3. The identity headers are forwarded as for every other `titration_*` tool.
4. The Tools table of `services/mcp/README.md` lists the three tools.

## Constraints

- No write tool for reports: a section is written by the page (epic 03). No logic in the tool; no change in `services/titration`.
- The generated client comes from the OpenAPI document; do not hand-write requests.
- One standard with Analysis: reuse what Analysis already has (component, hook, tool shape, wording pattern); when it lives inside `pages/analyses`, move it to a shared place and keep Analysis working, never copy it.
- The Assistant gets nothing a person does not have: no endpoint, check or state that exists only for it.
- Vocabulary: Assistant, Conversation, Plan; never "chat". No protected health information, tool input, tool result or text in any log.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A tool that returns the rows of a report table (the run tool does).
- Any tool named `get_output`, `validate_report`, `propose_sections` or `propose_binding`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
