# Ticket 02 · Writing the text and the report's versions

Feature: `report-artifact` · Epic: `02-report-service` · Size: M · Depends on: `02-report-service/01-report-model-and-create`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/brief.md` and `docs/modules/03-report/report-artifact/brief.md`
- `Titration.Application/Analyses/WritePage/`, `ListPageAnalysisVersions/`, `GetPageAnalysisVersion/`, `StartFromPageAnalysisVersion/` (use cases to mirror), `Titration.Api/Analyses/AnalysesEndpoints.cs` (`WritePage`, `ListVersions`, `GetVersion`, `StartFromVersion`), `Idempotency/IdempotencyKeyRequirement.cs`, `PageAnalysisRejections.cs`
- The report model made by ticket 01 of this epic

## Requirement

Routes on `/reports/pages/{id}`, mirroring the analysis's page and version routes. Report versions are dotted text. A report is created with no text and no version (`version` null); the first write makes `1.0.0`, and every later write moves only the second number: 1.1.0, 1.2.0, 1.3.0 and so on (1.9.0 is followed by 1.10.0).

1. **`PUT /reports/pages/{id}/text`**, body `{source, change?}`, header `X-Turn-Id` accepted. `source` is the report's whole Markdown text (a string, empty allowed). `change` is optional, one sentence of 1 to 120 characters. It makes the next version, always, even when the text is identical (the first write of a report makes `1.0.0`), and answers 200 with `{id, version}` (the new version). The version keeps its text, its `change` description, the time it was made, the name of the person and the turn id of the header (null without one). References are not checked here (ticket 03).
2. **`GET /reports/pages/{id}/versions`** answers 200 `{items: [...]}` newest first; each item `{version, description, madeAt, madeBy, madeWith, madeFrom, latest, madeInTurn}`: `madeFrom` is the version text it started from or null, `latest` is true for the newest only, `madeBy` is the shown name of the person, `madeWith` as the analysis's versions give it. A report that was never written has `items` empty; its first item, once written, is version "1.0.0".
3. **`GET /reports/pages/{id}/versions/{version}`** answers 200 with the item's fields plus `source` (that version's text), `analysis` (the same reference the report holds) and the other fields ticket 01's `GET /reports/pages/{id}` answers, as of that version where they depend on it. An earlier version is never altered by later ones. A version that does not exist, or is not dotted text of three numbers, answers 404 `version-not-found`.
4. **`POST /reports/pages/{id}/versions/{version}/start`**, body `{change?}`, headers `X-Turn-Id` and `Idempotency-Key` required (400 `idempotency-key-required` without it), as the analysis route does it: it makes the next version with the text of the earlier version `{version}`, `madeFrom` set to it, and answers 201 with the new version item; the same key again answers 200 with the same version and makes nothing. Starting from the newest version answers 409 `version-is-latest`.
5. `GET /reports/pages/{id}` answers the newest version's text as `source` and its number as `version` (null while never written, with `source` empty), and its `updatedAt` moves with every new version.
6. A report of another Organization or an unknown id answers 404 `report-not-found` on every route above. A body without `source` answers 400 `invalid_body`; a `change` longer than 120 characters or empty-after-trim answers 400 `invalid_body`.
7. Concurrent writes to one report each make their own version; no number is used twice.
8. The OpenAPI document names `WritePageReportText`, `ListPageReportVersions`, `GetPageReportVersion` and `StartFromPageReportVersion`.

## Acceptance

1. Writing `{source: "# A\n\nOne.", change: "First text"}` to a report with no version yet answers 200 with `version` "1.0.0"; writing again answers "1.1.0"; a third "1.2.0"; `GET /reports/pages/{id}` then shows `version` "1.2.0" and the third text.
2. The list has three items, newest first, versions "1.2.0", "1.1.0", "1.0.0"; only the first has `latest` true; "1.0.0" has description "First text"; before any write the list is empty; a write sent with `X-Turn-Id: t-1` shows `madeInTurn` "t-1" on its item and null where none was sent.
3. `GET .../versions/1.0.0` answers the first text even after later writes; `GET .../versions/9.9.0` and `.../versions/abc` answer 404 `version-not-found`.
4. Starting from "1.0.0" with a key answers 201 with version "1.3.0", `madeFrom` "1.0.0", and its text is the first text; versions "1.1.0" and "1.2.0" still hold their own texts; the same key again answers 200 and the list has four items (1.0.0 to 1.3.0).
5. Starting from the newest version answers 409 `version-is-latest`; with no `Idempotency-Key` answers 400 `idempotency-key-required`.
6. A body without `source` answers 400 `invalid_body`; a 121-character `change` answers 400 `invalid_body`.
7. Another Organization gets 404 `report-not-found` on write, list, get-version and start.
8. The OpenAPI document lists the four operations.

## Constraints

- AGENTS.md rule 9 vocabulary: Assistant, Conversation, Organization; never "chat", "commit", "mapping", "import", "sync".
- The earlier `reports` tables, `/reports` endpoints, pages and the MCP tools `titration_list_reports`, `titration_get_report`, `titration_list_report_run_outputs` are not changed.
- Only the second number of the version moves in this feature; the first and third stay 0 (pending row 292).
- The write route makes no other change to the report: title, analysis reference and Library state stay.
- Errors have the shape of the page-analysis routes (`ErrorDto` with `code` and `message`).
- No protected health information in logs: ids, versions and counts only, never titles, text or result values.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Checking `{{...}}` and `::figure` references (ticket 03).
- Saving to the Library (ticket 04).
- MCP tools, the Assistant, the web.
- Editing the title.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- The OpenAPI document is updated for every route this ticket adds or changes.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
