# Ticket 04 · Read an analysis and create one

Feature: `analysis-workbook` · Epic: `01-analyses-service` · Size: M · Depends on: `01-analyses-service/02-schema-and-seed`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0005-cqrs-clean-boundaries.md`, `docs/decisions/0014-titration-service.md`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-workbook/brief.md`, section Contract (the `Analysis`, `Block`, `Output` schemas, the defaults, the TPAD template, Start from the data)
- `services/titration/Titration.Application/Analyses/`, `Titration.Infrastructure/Analyses/`, `Titration.Api/Analyses/AnalysesEndpoints.cs` (from ticket 03 if it landed first; otherwise create them the same way), `Titration.Application/Commanding/` or the query dispatcher
- `docs/design/mockups/analysis/Create.dc.html`, `Create-Data.dc.html`, `Create-First.dc.html`

## Requirement

The query `GetAnalysis` and the commands `CreateAnalysisFromTemplate` and `CreateAnalysisFromData`, each a handler named after the action, with their Npgsql access and endpoints under `/analyses`:

- `GET /analyses/{id}` answers the whole `Analysis`: summary fields, period, service line, `dataAsOf` (the latest `dataAsOf` of its views), `views`, `run`, and `blocks` in position order with `outputs` (payload by kind: `table`, `chart`, `measures`, each with its `source`; a commentary block has no outputs, its `code` is the prose) and `clinicalDraft`. 404 `analysis-not-found`.
- `POST /analyses/from-template` `{ template, title, periodStart, periodEnd, serviceLine }` (requires `Idempotency-Key`): `template` must be `tpad` (anything else 400 `validation-failed`, message "Template not available"); creates a `draft` analysis with no folder, owner "Maya Okafor" (the session user of the sample context), `description` "Which discharges leave with tests still pending", `version` null, the seven template views, and the eight template blocks of the Contract with their default code and titles, block 1 out of the Document, every block with `summary` null and no outputs. Title blank answers 400 "Name is required"; `periodEnd` before `periodStart` answers 400 "Period end is before its start"; `serviceLine` outside the eight options answers 400 "Service line not available".
- `POST /analyses/from-data` `{ viewIds, title, periodStart, periodEnd, serviceLine }` (requires `Idempotency-Key`): `viewIds` non-empty and all existing (else 400 "Pick at least one view" or 404 `view-not-found`); creates a `draft` with those views, `description` "Started from <view names joined with ', '>", and one query block titled "<first view name> as a table" (two or more views: "<first view name> joined with <n> more"), code `select *\nfrom <first view>\nlimit 100` (several views: a join on `encounter_id` of each view, one `join` line per extra view), out of the Document, with one table output holding the first view's sample rows (`totalRows` the view's `rowCount`), `summary` "<n> sample rows", `source.output` "table", `source.ranAt` the creation time, `source.version` null, `source.dataAsOf` the view's.
- Both creations set `createdAt` and `updatedAt` to now and answer 201 with the `Analysis`; the same `Idempotency-Key` answers 200 with the same analysis.
- OpenAPI: `Analysis`, `Block`, `Output`, `Column`, `ClinicalDraft`, `ChartSpec` (as an open object) and the three operations; README lists them.

## Acceptance

1. Given the seed, when `GET /analyses/<Tests Pending at Discharge>`, then nine blocks with positions 1 to 9; block 1 `type` commentary, `language` markdown, `clinicalDraft.state` `needs-review`, `outputs` empty; block 2 `inDocument` false, `summary` "3,917 rows · 0.8 s", one output of kind `table` with 5 rows, `totalRows` 3917 and `source.version` "v1.2.0"; block 6 one output of kind `chart` whose `chart.series[0]` has 13 points; block 9 one output of kind `measures` with 4 entries; `run.version` "v1.2.0"; `dataAsOf` "2026-10-06T04:12:00Z"; `views` has 7 entries.
2. Given a new key, when `POST /analyses/from-template` with the TPAD defaults (title "Tests Pending at Discharge", 2026-07-01 to 2026-09-30, `all`), then 201 with `lifecycle` draft, `folderId` unsorted, 8 blocks, block 1 query out of the Document with `summary` null and no outputs, block 5 chart, block 8 measure; `GET /analyses?folder=unsorted` now has three items with the new one first.
3. Given a new key, when `POST /analyses/from-data` with `viewIds` `["encounters"]`, title "Encounters this quarter", the same period and `Hospital Medicine`, then 201 with one block titled "encounters as a table", `inDocument` false, `summary` "5 sample rows", a table output with 5 rows and `totalRows` 11482, `serviceLine` "Hospital Medicine".
4. Given the validation cases, then each answers the 400 or 404 of the Requirement with its message.
5. Given no database, then the three answer 503 `database-unavailable`.

## Constraints

- From ticket 02: the analysis-to-view link is the table `analysis_view_reads`; a chart output's stored payload is `{ "spec": ChartSpec, "datasets": {...} }`, so the `Output.chart` field exposes the stored `spec` (with the data the spec names inlined if `@helios/ui/charts` needs it).
- One handler per action named as in the Contract; no handler calls another; the template definition lives in the Domain or Application as data, not in SQL.
- Idempotency through the mechanism of ticket 03 (or create it here if this ticket lands first, in one place).
- Vocabulary in stored text: rule 9.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Block commands, clinical draft commands, views catalog (next tickets).
- Any running; the template blocks stay unrun.
- Describe it to the Assistant (`analysis-plans`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: handler tests for the template blocks, the from-data join text and the validations; endpoint tests for the shapes and codes; the OpenAPI test lists the three operation ids.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
