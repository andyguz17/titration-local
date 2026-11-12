# Ticket 03 · Create a report from the template, read it, list reports

Feature: `report-workbook` · Epic: `01-reports-service` · Size: M · Depends on: `01-reports-service/02-read-lists`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/report-workbook/brief.md` (Decisions, API contract)
- `docs/modules/03-report/report-workbook/brief.md` (where it disagrees with the feature brief, the feature brief wins)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/` ADR 0005, 0011, 0014, 0015, 0019
- `services/titration/README.md`, `services/titration/Titration.Infrastructure/Analyses/README.md`
- `services/titration/Titration.Application/Analyses/CreateAnalysisFromTemplate/`, `GetAnalysis/`, `ListAnalysesInFolder/` and `Titration.Api/Idempotency/` (the pattern)
- `services/titration/Titration.Tests/Analyses/AnalysisReadAndCreateEndpointTests.cs`, `AnalysisReadAndCreateHandlerTests.cs`

## Requirement

Three use cases of the API contract. Create report from template (`POST /reports`, `Idempotency-Key`): validates the title, that the template is ready, that the analysis is published and that the run is a finished whole-analysis run of it; creates the report as `draft`, version `1.0.0`, with the template's sections empty and the appendix "Sources". Get report (`GET /reports/{id}`): the report with its analysis (id, name, version of the run), its run (id, ran at, data as of) and its sections in order with `state`, `source` and `bindings`. List reports (`GET /reports`): newest first, with `status` and `search` (title contains, case-insensitive) filters, and `waitingFor` = "N sections empty" while any section of kind `section` is empty, else null; `approver` is always null.

## Acceptance

Observable statements; the validator checks them from the outside, once the whole feature is implemented.

1. `POST /reports` with a valid body answers 201 with `status` `draft`, `version` `1.0.0`, five sections (four of kind `section` in state `empty` with the template's title, intent and needs, then the `appendix` "Sources") and `dataAsOf` equal to the run's.
2. The same `Idempotency-Key` sent twice answers the same report id; the report exists once.
3. An empty title answers 422 `title_required`; `templateId` `board-opportunity-review` answers 422 `template_not_available`; a draft analysis answers 422 `analysis_not_published`; an unknown run, or a run of another analysis, answers 422 `run_not_found`.
4. `GET /reports/{id}` answers the report; an unknown id answers 404 `report_not_found`.
5. `GET /reports` lists the new report first with `waitingFor` "4 sections empty" and `approver` null; `?status=draft` includes it, `?status=in-review` does not; `?search=` with part of its title in another letter case includes it.
6. A report created for one Organization is not listed or read by another.
7. The log line of a created report carries the Organization, report, analysis and run ids and not the title.
8. The paths and schemas are in `services/titration/openapi/titration.json`.

## Constraints

- The feature brief (Decisions, API contract) binds: nothing is seeded; no report, analysis or run is inserted by a migration, a fixture loaded at start or sample code.
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Plan, Organization, data as of; never chat, tenant, import or sync.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- `status` accepts `draft`, `in-review`, `approved`, `published`; any other value answers 400 as the service's validation does.

## Out of scope

- Updating or deleting a report; changing its title.
- Section text (ticket 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with the Organization, report and run ids; no protected health information, no secrets, no section text.
- Nothing committed; the report lists the files touched.
