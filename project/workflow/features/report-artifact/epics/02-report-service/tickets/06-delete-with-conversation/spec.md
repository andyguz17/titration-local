# Ticket 06 · Removing reports with their Conversation

Feature: `report-artifact` · Epic: `02-report-service` · Size: S · Depends on: `02-report-service/01-report-model-and-create`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/brief.md` and `docs/modules/03-report/report-artifact/brief.md`
- `Titration.Application/Analyses/DeleteConversationAnalyses/`, `Titration.Application/Analyses/Pages/ConversationAnalysesCleared.cs`, `Titration.Api/Analyses/AnalysesEndpoints.cs` (`DeleteConversationAnalyses`, `DeleteAnalysis`), `Titration.Application/Analyses/DeletePageAnalysis/`
- Who calls the analysis route when a Conversation is deleted: search `services/assistant` for `delete-by-conversation`, and the web's Conversation deletion in `apps/web/src/`

## Requirement

1. **`POST /reports/pages/delete-by-conversation`**, body `{conversationIds: [...]}`, mirroring `POST /analyses/pages/delete-by-conversation` (same validation: a missing list or an empty id answers 400 `invalid_body`): it removes every report of those Conversations in the Organization that is NOT saved to the Library, with all their versions and kept copies, and answers 204. Saved reports stay. A Conversation with no report is not an error. Whoever deletes a Conversation calls this route where it already calls the analysis one (find the place; add the call beside it, so a Conversation deleted from the web removes its unsaved reports too).
2. **`DELETE /reports/pages/{id}`** removes one report, saved or not, with its versions and kept copy, and answers 204; an unknown id or another Organization's answers 404 `report-not-found`. After it the report is no longer listed by `GET /library`, `GET /analyses/{id}/used-in` or `GET /reports/pages?conversationId=`.
3. **Deleting an analysis** (`DELETE /analyses/{id}`, its existing rules unchanged) never deletes or breaks a report that uses it: the report still answers 200 on every route, `analysis.deleted` is true, its values read `sourceDeleted` (ticket 03), it still appears in the Library when saved, and `GET /analyses/{id}/used-in` of the deleted analysis answers 404.
4. Both new routes are named `DeleteConversationReports` and `DeletePageReport` in the OpenAPI document.

## Acceptance

1. Two reports in Conversation C, one saved and one not, and one unsaved report in Conversation D: `POST /reports/pages/delete-by-conversation` with `["C"]` answers 204; the unsaved C report answers 404, the saved one 200, the D report 200.
2. The analysis the reports use is untouched by that call.
3. The same call with a missing list, or with an empty id, answers 400 `invalid_body`; with an unknown Conversation answers 204.
4. Another Organization calling it with `["C"]` removes nothing of this Organization's.
5. `DELETE /reports/pages/{id}` answers 204 for a saved report and then `GET` answers 404 and the Library list no longer has it; an unknown id answers 404 `report-not-found`; another Organization's answers 404 and removes nothing.
6. After `DELETE /analyses/{analysisId}` of an analysis a saved report uses, the report answers 200 with `analysis.deleted` true, `analysis.title` and `analysis.version` still kept, every `values` entry `sourceDeleted` true; `GET /library` still lists it; its versions still list and open.
7. Deleting a Conversation in the app removes its unsaved reports (the caller of the analysis route also calls the report route; its test covers it).

## Constraints

- AGENTS.md rule 9 vocabulary: Assistant, Conversation, Organization; never "chat", "commit", "mapping", "import", "sync".
- The earlier `reports` tables, `/reports` endpoints, pages and the MCP tools `titration_list_reports`, `titration_get_report`, `titration_list_report_run_outputs` are not changed.
- Removal deletes rows of this Organization only.
- No report is ever removed by deleting an analysis.
- Errors have the shape of the page-analysis routes (`ErrorDto` with `code` and `message`).
- No protected health information in logs: ids, versions and counts only, never titles, text or result values.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The rules of deleting an analysis.
- The MCP tools.
- The web.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- The OpenAPI document is updated for every route this ticket adds or changes.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
