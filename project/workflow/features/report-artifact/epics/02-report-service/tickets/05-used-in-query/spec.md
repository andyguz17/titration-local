# Ticket 05 · Which reports use an analysis

Feature: `report-artifact` · Epic: `02-report-service` · Size: S · Depends on: `02-report-service/01-report-model-and-create`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/brief.md` and `docs/modules/03-report/report-artifact/brief.md`
- `Titration.Api/Analyses/AnalysesEndpoints.cs` (`GetAnalysis` and its 404), `Titration.Application/Analyses/GetAnalysis/`, `PageAnalysisGuard.cs`
- The report storage made by ticket 01 of this epic

## Requirement

`GET /analyses/{id}/used-in`, Organization-scoped, answers 200 with a list (a bare JSON array) of the reports of the Organization that are pinned to that analysis, newest report update first:

`[{reportId, title, reportVersion, inLibrary, conversationId, usesAnalysisVersion, isNewestAnalysisVersion}]`

`reportVersion` is the report's newest version (dotted text; null while its text was never written), `inLibrary` whether it is saved, `usesAnalysisVersion` the analysis version number the report is pinned to, `isNewestAnalysisVersion` whether that is the analysis's newest version now. An analysis used by no report answers `[]`. An unknown analysis, another Organization's, or one made of blocks answers 404 (`analysis-not-found` for an unknown or foreign id). Draft and saved reports are both listed. The OpenAPI document names the operation `ListAnalysisUsedIn`.

## Acceptance

1. With two reports on analysis A, one pinned to its newest version and one to an earlier version, the answer has two items with the right `usesAnalysisVersion`; the earlier one has `isNewestAnalysisVersion` false.
2. After the analysis gets a newer version, the item that was newest now has `isNewestAnalysisVersion` false.
3. The first item is the report updated last (writing text to the other one moves it first).
4. A saved report shows `inLibrary` true and a draft false; `conversationId` and `reportVersion` are the report's.
5. An analysis no report uses answers 200 `[]`.
6. An unknown analysis id answers 404 `analysis-not-found`; another Organization asking for A answers 404 `analysis-not-found` and never lists the first Organization's reports.
7. The OpenAPI document lists `ListAnalysisUsedIn`.

## Constraints

- A report that has no text yet (no version) is not listed: `used-in` answers only reports that have at least version 1.0.0.
- AGENTS.md rule 9 vocabulary: Assistant, Conversation, Organization; never "chat", "commit", "mapping", "import", "sync".
- The earlier `reports` tables, `/reports` endpoints, pages and the MCP tools `titration_list_reports`, `titration_get_report`, `titration_list_report_run_outputs` are not changed.
- The route does not use the page-analysis refusals of the block routes in a way that changes `GET /analyses/{id}` or any other existing route.
- Reports of a deleted analysis cannot be asked for here (the analysis answers 404).
- Errors have the shape of the page-analysis routes (`ErrorDto` with `code` and `message`).
- No protected health information in logs: ids, versions and counts only, never titles, text or result values.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A History view.
- The newer-version notice or moving a report to it (pending row 235).
- The web control "Used in N reports" (epic 06).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- The OpenAPI document is updated for every route this ticket adds or changes.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
