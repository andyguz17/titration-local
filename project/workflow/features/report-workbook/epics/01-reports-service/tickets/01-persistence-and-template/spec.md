# Ticket 01 · Reports persistence, domain and the Executive briefing template

Feature: `report-workbook` · Epic: `01-reports-service` · Size: L · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/report-workbook/brief.md` (Decisions, API contract)
- `docs/modules/03-report/report-workbook/brief.md` (where it disagrees with the feature brief, the feature brief wins)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/` ADR 0005, 0011, 0014, 0015, 0019
- `services/titration/README.md`, `services/titration/Titration.Infrastructure/Analyses/README.md`
- `services/titration/Titration.Infrastructure/Database/Migrations/` (the last is `028_chart_kinds_sample.sql`) and `Database/ProductDatabase.cs`
- `services/titration/Titration.Domain/Analyses/` and `Titration.Infrastructure/Analyses/NpgsqlAnalysisWriter.cs` (the pattern)
- `services/titration/Titration.Tests/Analyses/AnalysesMigrationsTests.cs`, `VersionsPersistenceTests.cs`, `TestContainers.cs`
- `docs/design/mockups/report/build_report.py` lines 129-134 (`SECTIONS`: the four sections, their intent and what each needs)

## Requirement

The service owns reports. A migration creates the tables for reports, their sections and their bindings, Organization-scoped. The domain has Report (id, Organization, title, template, analysis, run, status `draft`, version `1.0.0`), Section (order, kind `section` or `appendix`, title, intent, needs, Markdown source) and Binding (section, kind `number`, `table` or `figure`, ref). The report templates are product data in code, not rows: Executive briefing (`executive-briefing`, ready, four sections: One-page summary, Three findings, Three actions, Measurement plan, with the intents and needs of the generator) and Board opportunity review, Service-line scorecard and Intervention results (later). A reader and a writer port with their PostgreSQL adapters store and load a report with its sections and bindings.

## Acceptance

Observable statements; the validator checks them from the outside, once the whole feature is implemented.

1. The migration applies on an empty database and on a database at migration 028, and `ProductDatabase` records it with its checksum.
2. After every migration ran, the reports, sections and bindings tables hold zero rows, with `SeedSamples` true and false.
3. A report saved through the writer port is read back through the reader port with the same title, analysis id, run id, status `draft`, version `1.0.0` and its sections in order.
4. A report of one Organization is not returned for another Organization.
5. The template catalog returns `executive-briefing` as ready with four sections and three templates as later.
6. A binding row holds a section, a kind and a ref and no value column of any kind.

## Constraints

- The feature brief (Decisions, API contract) binds: nothing is seeded; no report, analysis or run is inserted by a migration, a fixture loaded at start or sample code.
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Plan, Organization, data as of; never chat, tenant, import or sync.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- Tests live in `services/titration/Titration.Tests/Reports/`, namespace `Titration.Tests.Reports`.
- Deleting an analysis that a report uses is not handled here (pending row 183): no foreign key that would block `DeleteAnalysis`; store the analysis and run ids as plain references.

## Out of scope

- Any endpoint (tickets 02 to 04).
- Statuses other than `draft`, version changes, approver, comments.
- Changing `used_by_reports` of the Analysis folders.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with the Organization, report and run ids; no protected health information, no secrets, no section text.
- Nothing committed; the report lists the files touched.
