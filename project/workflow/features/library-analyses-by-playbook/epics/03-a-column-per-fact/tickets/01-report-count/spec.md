# Ticket 01 · How many reports an analysis has

Feature: `library-analyses-by-playbook` · Epic: `03-a-column-per-fact` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/11-library/library-analyses-by-playbook/brief.md`
- `docs/design/modules/11-library/brief.md`
- `.agents/skills/backend/SKILL.md`, `services/titration/README.md`, `docs/decisions/0015-openapi-contract-titration-web.md`
- `services/titration/Titration.Api/Analyses/LibraryEndpoints.cs`, `services/titration/Titration.Application/Analyses/ListLibrary/`, `services/titration/Titration.Application/Analyses/Pages/LibraryListDto.cs`, `services/titration/Titration.Infrastructure/Analyses/Pages/NpgsqlLibraryReader.cs`
- `services/titration/Titration.Tests/Analyses/ListLibraryTests.cs`, `ListLibraryHandlerTests.cs`, `services/titration/Titration.Tests/Reports/LibraryReportsTests.cs`
- `services/titration/Titration.Infrastructure/Reports/Pages/NpgsqlPageReportReader.cs` (the list behind "Used in")
- `services/mcp/Titration/PageAnalysisVersionTools.cs` (`titration_list_library`), `services/mcp/README.md`, `services/mcp/Titration.Mcp.Tests/PageAnalysisVersionToolTests.cs`

Where the repo's feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

`ListLibrary` (`GET /library`) says, for every analysis, how many reports were made from it.

- Each item has `reportCount`: a whole number for an analysis, 0 included; null for a report.
- It counts every report of that analysis in the Organization, from any version: the same number that "Used in N reports" shows. It does not depend on the search.
- The Assistant's `titration_list_library` passes it through, and its description says what it lists: analyses and reports, and how many reports each analysis has. State what it does; nothing about what it does not do.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `reportCount` of an analysis equals the number of reports in the list of its `GET /analyses/{id}/used-in`.
2. An analysis with no report answers 0; a report answers null.
3. A deleted report is no longer counted.

## Constraints

- One read for the page of items, not one per row.
- Order, paging, counts and errors of the endpoint do not change.
- Another Organization's reports are never counted.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- Order by playbook (epic 04).
- A migration: none is needed.

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- `pnpm --filter @titration/titration test` and `pnpm --filter @titration/mcp test` are green; the web types are regenerated and `pnpm --filter @titration/web check` is green.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
