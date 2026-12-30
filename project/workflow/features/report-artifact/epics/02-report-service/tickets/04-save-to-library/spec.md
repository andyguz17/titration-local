# Ticket 04 · Saving a report to the Library

Feature: `report-artifact` · Epic: `02-report-service` · Size: M · Depends on: `02-report-service/02-write-and-versions`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/brief.md` and `docs/modules/03-report/report-artifact/brief.md`
- `Titration.Application/Analyses/SaveAnalysisToLibrary/`, `Titration.Application/Analyses/ListLibrary/`, `Titration.Application/Analyses/Pages/LibraryListDto.cs`, `Titration.Api/Analyses/LibraryEndpoints.cs`, `Titration.Api/Analyses/AnalysesEndpoints.cs` (`SaveAnalysisToLibrary`), `Titration.Application/Organizations/People.cs`
- The earlier library-page validations under `/home/andres/Helios/titration/.claude/workflow/features/library-page/epics/02-library-list/` (their step 6, `kind=report` answering 400, no longer holds)
- Web types are generated from the OpenAPI file; read how `apps/web` builds them (`apps/web/README.md`)

## Requirement

1. **`PUT /reports/pages/{id}/library`**, no body, exactly as `PUT /analyses/{id}/library` does it: the first save marks the report as kept in the Library and answers 201 `{inLibrary: true, savedAt, savedBy}` (`savedBy` the shown name of the person); every later save answers 200 with the same mark and changes nothing. Saving makes no version and changes no text. A report whose text was never written (`version` null) answers 409 `report-not-written`. `GET /reports/pages/{id}` answers `inLibrary` true and `savedAt` after the first save.
2. **`GET /library`** lists reports as rows beside analyses, most recently updated first, in one ordering and one paging (`cursor`, `limit`) across both kinds. A report row: `id`, `kind` "report", `title`, `origin` (as the analysis rows give it: kind, name, version), `version` (the report's own version as dotted text, for example "1.0.0"), `dataAsOf` (the data date of the analysis version the report is pinned to, as `analysis.dataAsOf`), `owner` (shown name), `updatedAt`. Only reports saved to the Library are listed. DTO change: `LibraryItemDto.version` becomes a value that is a number for an analysis row and dotted text for a report row, `LibraryItemKind` gains `Report` (wire value "report", the same form `analysis` has), and `LibraryCountsDto` gains `reports`; the OpenAPI document shows both and the web's generated types are regenerated from it.
3. **Counts**: `counts.all` is analyses plus reports; `counts.analyses` the analyses; `counts.reports` the reports; all three are of the whole result of the query (kind and search applied), not of the page returned, as the existing counts are.
4. **Kind filter**: `kind=report` lists only reports, `kind=analysis` only analyses, `kind=all` or none both; any other value answers 400 `library-kind-unknown` (its message now names the three kinds).
5. **Search**: `q` matches report titles the way it matches analysis titles (case-insensitive, same length limit), and the owner's name as for analyses.
6. Another Organization sees none of this Organization's reports.

## Acceptance

1. `PUT /reports/pages/{id}/library` on a report with text answers 201 with `inLibrary` true, `savedAt` and `savedBy` "Maya Okafor"; again answers 200 with the same `savedAt`; the report's `version` and `source` are the same before and after, and the list of versions has no new item.
2. On a report with no text yet (`version` null) it answers 409 `report-not-written` and `GET` shows `inLibrary` false.
3. `GET /library` has an item with `kind` "report", the report's title, `origin.kind` "assistant", `version` equal to the report's version (a text such as "1.0.0"), `dataAsOf` equal to the pinned analysis version's, `owner` "Maya Okafor", and `updatedAt` of today; a report not saved is absent.
4. `counts.reports` is 1 or more, `counts.all` equals `counts.analyses` plus `counts.reports`; `kind=report` lists only reports and its `counts.reports` equals the number of reports; `kind=analysis` lists none.
5. `q` with a word of the report's title lists it; `q` with a word it does not have does not.
6. Another Organization's `GET /library` lists none of these reports and its counts do not include them.
7. `PUT /reports/pages/{id}/library` of another Organization answers 404 `report-not-found`.
8. The OpenAPI document lists `SavePageReportToLibrary` and shows `report` in the kind and `reports` in the counts.

## Constraints

- AGENTS.md rule 9 vocabulary: Assistant, Conversation, Organization; never "chat", "commit", "mapping", "import", "sync".
- The earlier `reports` tables, `/reports` endpoints, pages and the MCP tools `titration_list_reports`, `titration_get_report`, `titration_list_report_run_outputs` are not changed.
- Library rows of analyses keep answering exactly as before, `version` a number.
- Saving never changes `updatedAt` of the report's versions and makes no version.
- Errors have the shape of the page-analysis routes (`ErrorDto` with `code` and `message`).
- No protected health information in logs: ids, versions and counts only, never titles, text or result values.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Opening a saved report from the Library (web).
- A Status column (pending row 286).
- The MCP tool `titration_save_report_to_library`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- The OpenAPI document is updated for every route this ticket adds or changes.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
