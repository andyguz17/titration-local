# Ticket 02 · Home shows real reports, not fixed rows

Feature: `report-workbook` · Epic: `06-document` · Size: S · Depends on: `01-reports-service/03-create-and-get-report`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/report-workbook/brief.md` (Decisions, API contract)
- `docs/modules/03-report/report-workbook/brief.md` (where it disagrees with the feature brief, the feature brief wins)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/` ADR 0005, 0011, 0014, 0015, 0019
- `services/titration/README.md`, `services/titration/Titration.Infrastructure/Analyses/README.md`
- `services/titration/Titration.Infrastructure/Home/SampleRecentItemsReader.cs`, `SampleAttentionReader.cs` (both say a Report producer replaces their report rows)
- `docs/design/modules/01-home/brief.md` (recent items, Needs you)
- `apps/web/src/pages/home/Margin.test.tsx`, `NeedsYou.test.tsx`, `HomeLanding.dark.test.tsx` (they assert links to `/reports`)
- `services/titration/Titration.Tests/` Home tests

## Requirement

Home stops inventing a report. The hard-coded "Q3 2026 Executive Briefing" entries leave the recent items and the attention rows. Recent items include the Organization's real reports, most recently updated first, each by its title with the target `("reports", <id>)`, which the web opens at `/reports/<id>`; with no report, Home shows no report row. No attention row about a report exists in this release (approval arrives later). Every other Home row is unchanged.

## Acceptance

Observable statements; the validator checks them from the outside, once the whole feature is implemented.

1. On a database with no report, the Home answers hold no item whose target kind is `reports` and no text "Q3 2026 Executive Briefing".
2. After a report is created, the recent items hold it by its title with its id as target, and the web row opens `/reports/<id>`.
3. The other recent and attention items are the same as before this ticket.
4. The web tests of Home pass against the new answers.

## Constraints

- The feature brief (Decisions, API contract) binds: nothing is seeded; no report, analysis or run is inserted by a migration, a fixture loaded at start or sample code.
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Plan, Organization, data as of; never chat, tenant, import or sync.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- Touch only the report rows of the two readers; do not restructure Home.
- If removing the rows leaves a Home state no artboard draws, report BLOCKED with the state instead of deciding it.

## Out of scope

- Attention rows for approval or changes requested (pending row 23).
- Any other sample row of Home.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with the Organization, report and run ids; no protected health information, no secrets, no section text.
- Nothing committed; the report lists the files touched.
- `pnpm --filter @titration/web test` is green.
