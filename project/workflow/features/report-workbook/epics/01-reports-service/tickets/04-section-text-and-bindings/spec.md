# Ticket 04 · Section text, bindings with their source, the Sources appendix

Feature: `report-workbook` · Epic: `01-reports-service` · Size: L · Depends on: `01-reports-service/03-create-and-get-report`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/report-workbook/brief.md` (Decisions, API contract)
- `docs/modules/03-report/report-workbook/brief.md` (where it disagrees with the feature brief, the feature brief wins)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/` ADR 0005, 0011, 0014, 0015, 0019
- `services/titration/README.md`, `services/titration/Titration.Infrastructure/Analyses/README.md`
- `docs/design/modules/03-report/brief.md` walkthrough points 5 and 6, "Deliberately hidden"
- `docs/design/mockups/report/build_report.py`, `b_source` (the tokens and lines) and `s_sources` (the appendix)
- `services/titration/Titration.Application/Analyses/UpdateAnalysis/` (the pattern), `Titration.Application/Analyses/OutputPayload.cs`

## Requirement

Update section text (`PUT /reports/{id}/sections/{sectionId}`, body `{ source }`). The source is Markdown. A number is a token `{{<output>.<field>}}`; a table is a line `::table <output>` and a figure a line `::figure <output>`, each optionally followed by ` · title "<text>"`. On save the service reads the tokens and lines, checks every ref against what the report's run offers (the same items as List outputs of a run), rejects the whole save with 422 `unknown_binding` naming the first ref it does not have, and otherwise stores the source and replaces the section's bindings. A section with text is `written`; with an empty or blank source it is `empty` again. Get report returns, per binding, its kind, ref, title, the value (a number) or the payload (a table's columns and rows, a figure's chart specification and data as the analysis run output holds them) and its source: output, analysis name, version, run id, ran at, data as of. The appendix "Sources" is written by the service on read: one line saying which analysis, version and run every number comes from, then one entry per output used with where it is used; it cannot be saved (409 `section_read_only`).

## Acceptance

Observable statements; the validator checks them from the outside, once the whole feature is implemented.

1. Saving a text with one `{{ref}}` of the run answers 200; the section is `written`; its `bindings` hold one `number` with the value the run has and `source` with `output`, `analysisName`, `version`, `runId`, `ranAt`, `dataAsOf`.
2. Saving a text with a `::table <output>` line adds a `table` binding whose payload has the table's columns and rows.
3. Saving a text with `{{nothing.here}}` answers 422 `unknown_binding` naming `nothing.here`, and the section keeps the previous text and bindings.
4. A digit typed as plain text is saved as text and creates no binding.
5. Saving an empty source sets the section back to `empty` and removes its bindings.
6. `waitingFor` of the report in `GET /reports` drops by one for each written section and is null when none is empty.
7. The appendix lists each output used once, and saving it answers 409 `section_read_only`.
8. A report of another Organization answers 404. No log line holds section text.
9. The path and schemas are in `services/titration/openapi/titration.json`.

## Constraints

- The feature brief (Decisions, API contract) binds: nothing is seeded; no report, analysis or run is inserted by a migration, a fixture loaded at start or sample code.
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Plan, Organization, data as of; never chat, tenant, import or sync.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- The value is never stored: it is read from the stored run output on every read of the report.
- The token and line syntax above is the contract the web writes; do not accept other spellings.

## Out of scope

- Separate endpoints to place or remove a binding: the source is the single stored form.
- Table cells as numbers, row or column choices, figure settings (pending row 191).
- A report whose analysis was deleted (pending row 183).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with the Organization, report and run ids; no protected health information, no secrets, no section text.
- Nothing committed; the report lists the files touched.
