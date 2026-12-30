# Ticket 01 · The report model and creating a report

Feature: `report-artifact` · Epic: `02-report-service` · Size: L · Depends on: `01-design-to-repo/01-fold-proposal-boards`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/brief.md` (decisions 1, 2; Givens) and `docs/modules/03-report/report-artifact/brief.md`
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (points 2, 3 and 6: calculations, `name.field`, results stored per request)
- `services/titration/README.md`
- Existing code this extends, as the analysis does it: `Titration.Api/Analyses/AnalysesEndpoints.cs` (`CreatePageAnalysis`, `TurnIdHeader`, `AcceptTurnId`), `Titration.Application/Analyses/CreatePageAnalysis/`, `Titration.Application/Analyses/Pages/` (`PageAnalysisDto`, `PageAnalysisGuard`, `PageAnalysisRejections`, `PageAnalysisVersionContent`), `Titration.Domain/Analyses/Pages/`, `Titration.Application/Organizations/People.cs`, migrations `036_page_analyses.sql`, `044_page_analysis_versions.sql`, `045_page_analysis_version_results.sql`; the earlier `029_reports.sql` and `Titration.Application/Reports/` are the OLD model: do not change them.
- Block identity of a page: in the `analysis-page-craft` code (merged on main before this ticket runs) `Titration.Domain/Analyses/Pages/PageBlock.cs` and migration `049_page_analysis_block_fingerprints.sql`: a block is identified by its `fingerprint`, with its `line` and `order`, stored per version in `blocks`.

## Requirement

Create the new report model beside the earlier one, and two routes.

1. **Model and storage.** A new migration, numbered after the highest one in `Titration.Infrastructure/Database/Migrations/` on main when the ticket runs, with new tables only (the earlier `reports` tables stay as they are). A report belongs to an Organization and to a Conversation (by id). It keeps: title, the text (Markdown source, empty text at creation), its own version (none yet: it is null until the first text is written, ticket 02 makes it `1.0.0`), `preparedBy` (the predefined person of the request and the Organization), `origin` copied from the analysis (kind `assistant`, or the playbook's name and version), the id of the analysis and the number of the analysis version it is pinned to, the time it was created and last updated, and the id of the turn that made its newest version (null when none). The ticket also lays the storage the later tickets use: one row per report version (ticket 02), the Library mark (ticket 04) and the kept copy described next. Report versions are dotted text; the first write makes `1.0.0`, and only the second number moves after that. A report is created with no text and no version, as a page analysis is created with no page.
2. **The kept copy.** When a report is created it keeps, as part of the report, (a) the finished results of the calculations of the pinned analysis version, each with its calculation name, parameters, columns, rows, row count and `dataAsOf`, (b) the page source of the pinned version, and (c) every block of that page with its identity (fingerprint, line, order) as the pinned version stores them. For the newest version of the analysis the results are read at that moment from what the analysis holds now (the same read the analysis's own version content uses for its newest version) and stored; for an earlier version the snapshot that version keeps is copied. Nothing is read from the analysis again for this report: later data, later calculation runs or later analysis versions never change what the report holds. A calculation with no finished result in that version is simply not kept.
3. **`POST /reports/pages`**, body `{title, conversationId, analysisId, analysisVersion?}`, header `X-Turn-Id` accepted as on `POST /analyses/pages`. `analysisVersion` is the analysis's integer version number, default the newest. Answer 201 with `id`, `version` null and `analysis` `{id, title, version, dataAsOf}`; it may carry the other fields `GET` answers. `analysis.dataAsOf` follows the rule the Library list uses for the data date of an analysis (`Titration.Application/Analyses/ListLibrary`): the oldest `dataAsOf` among the newest finished result of each calculation and parameter set, here taken from the kept results of the pinned version; null when none is kept.
4. **`GET /reports/pages/{id}`** answers 200: `id`, `title`, `source` (text), `version` (null until the first text is written), `conversationId`, `inLibrary` (false until ticket 04), `savedAt` (null), `preparedBy` `{person, organization}` where `person` is the shown name of the person (for the development default "Maya Okafor") and `organization` is the Organization's name or id as the service knows it, `origin` `{kind, name, version}` copied from the analysis, `analysis` `{id, title, version, dataAsOf, deleted}` (`deleted` false here; ticket 06 makes it true), `values` `{numbers: [], figures: []}` and `offers` `{calculations: [], blocks: []}` (ticket 03 fills both: `values` the numbers resolved from the kept results and the figures with their fingerprint, line, order, the pinned version's page source and the kept results the block reads, all marked `sourceDeleted` with no value once the analysis no longer exists; `offers` the pinned version's calculations with their fields and every block with fingerprint, line, order), `madeInTurn`, `updatedAt`.
5. **`GET /reports/pages?conversationId=<id>`** answers 200 with a list `[{id, title, version, inLibrary}]` (`version` null before the first write) of the reports of that Conversation in the Organization, newest update first; an unknown or another Organization's Conversation answers `[]`; a missing `conversationId` answers 400 `invalid_body`.
6. **Errors**, same shape as the page-analysis routes (`ErrorDto` with `code` and `message`): 404 `analysis-not-found` when no analysis of the Organization has that id; 409 `analysis_is_a_block_analysis` for an analysis made of blocks; 409 `analysis-not-in-library` when the analysis is not saved to the Library; 404 `version-not-found` when `analysisVersion` is not a version of that analysis; 400 `invalid_body` when `title` (1 to 200 characters) or `conversationId` or `analysisId` is missing or empty; 404 `report-not-found` from `GET` for an unknown id or another Organization's. The checks run in this order: body, analysis exists, model, in the Library, version.
7. The OpenAPI document (`/openapi/v1.json`, and the committed copy the repo keeps, if any) names `CreatePageReport`, `GetPageReport` and `ListPageReports`, with their bodies, answers and error codes.
8. Logs carry organization id, user id, report id, analysis id and versions only; no title, text or result values.

## Acceptance

1. A saved analysis A with a finished calculation result: `POST /reports/pages` answers 201, `version` null, `analysis.id` A, `analysis.version` its newest version, `analysis.dataAsOf` equal to the result's `dataAsOf`.
2. `GET /reports/pages/{id}` answers the fields of point 4 with `source` "", `version` null, `inLibrary` false, `preparedBy.person` "Maya Okafor", `origin.kind` "assistant".
3. `analysisVersion` set to an earlier version number makes a report whose `analysis.version` is that number.
4. After the analysis gets a newer version and its calculation is run again with different data, the report still answers the same `analysis.version` and `analysis.dataAsOf`.
5. An analysis that is not saved to the Library answers 409 `analysis-not-in-library` and no report is stored.
6. An unknown analysis id answers 404 `analysis-not-found`; an unknown `analysisVersion` answers 404 `version-not-found`; a body without a title answers 400 `invalid_body`.
7. Another Organization asking for the report gets 404 `report-not-found`; it asking to create from the first Organization's analysis gets 404 `analysis-not-found`.
8. `GET /reports/pages?conversationId=<id>` lists exactly the reports made in that Conversation and none of another Organization.
9. The earlier `/reports` routes and tables behave as before (their tests pass untouched).
10. The OpenAPI document lists the three operations.

## Constraints

- The literal path segment `pages` must never be read as an earlier report's id: `/reports/pages...` belongs to the new model, `/reports/{id}` stays the old one's.
- AGENTS.md rule 9 vocabulary in every message, name and log: Assistant, Conversation, Organization; never "chat", "commit", "mapping", "import", "sync".
- A new model beside the old one: no change to the earlier `reports` tables, `/reports` endpoints, pages, or the MCP tools `titration_list_reports`, `titration_get_report`, `titration_list_report_run_outputs`.
- Mirror the analysis's structure (command and query handlers, reader and writer interfaces, Npgsql implementations, rejections as `RequestRejectedException`); a new pattern or dependency must be named in the report.
- No data is migrated; no seed data.
- No protected health information in logs; result values are never logged.

## Out of scope

- Writing the text and report versions (ticket 02), checking and resolving references (ticket 03), the Library (ticket 04), `used-in` (ticket 05), deletion rules (ticket 06).
- MCP tools, the Assistant, the web.
- Moving a report to a newer analysis version (pending row 235).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green (the commands the service README names).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
