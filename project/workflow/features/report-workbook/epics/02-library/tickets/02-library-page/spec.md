# Ticket 02 · The library page in every state

Feature: `report-workbook` · Epic: `02-library` · Size: M · Depends on: `02-library/01-web-service-layer`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/report-workbook/brief.md` (Decisions, API contract)
- `docs/modules/03-report/report-workbook/brief.md` (where it disagrees with the feature brief, the feature brief wins)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/` ADR 0012, 0013, 0015
- `docs/design/modules/03-report/brief.md` v3 (walkthrough, States, Decision log)
- `apps/web/README.md`
- `docs/design/mockups/report/`: `Main.dc.html`, `Main-Empty.dc.html`
- `apps/web/src/pages/analyses/AnalysesLanding.tsx`, `AnalysesTable.tsx`, `AnalysesLanding.states.test.tsx`, `AnalysesPages.dark.test.tsx`, `updated.ts`
- `packages/ui/src/components/`: `page-head`, `tabs/segmented.tsx`, `list-search`, `table`, `lifecycle-badge`, `freshness`, `empty`

## Requirement

The Reports page as `Main` and `Main-Empty` draw it. Page head "Reports" with its lede, Ask and New report. A segmented status filter (All, Draft, In review, Approved, Published) with counts and a search box "Search reports". A plain table: Report (title, and under it the template name and what it waits for, for example "Executive briefing · 4 sections empty"), Status (lifecycle badge), Version, Data as of, Approver ("—"), Updated. A foot line with the count. Selecting a row opens `/reports/:id`. New report opens `/reports/new`. States: empty ("No reports yet", one line that a report is written from a run of a published analysis, New report); a filter or search with no match says so in place and keeps the filter; loading shows skeleton rows in place; a failed read says so with Retry; service unavailable keeps what was loaded readable, hides New report and says the service is unavailable in the head.

## Acceptance

Observable statements; the validator checks them from the outside, once the whole feature is implemented.

1. With no report the page shows "No reports yet" and New report, and no table.
2. A created report appears as a row with its title, "Executive briefing · 4 sections empty", the Draft badge, `1.0.0`, the data as of of its run, "—" and when it was updated.
3. Choosing In review shows no rows and a line that says no report matches; choosing Draft shows the report again.
4. Typing part of the title in another letter case leaves only matching rows; clearing it restores the list.
5. Selecting the row opens the report's Editor; New report opens `/reports/new`.
6. Loading, a failed read with Retry, and service unavailable (no New report, the notice in the head) each render as described, in light and dark.

## Constraints

- The feature brief (Decisions, API contract) binds: nothing is seeded; no report, analysis or run is inserted by a migration, a fixture loaded at start or sample code.
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Plan, Organization, data as of; never chat, tenant, import or sync.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- A control of a later feature is rendered in its place, disabled, with the word "Later" (a choice in a list reads "Later release"); it never opens anything.
- Build only what the artboards draw; an undrawn state is reported as BLOCKED, never decided in code. Artboard copy that would be untrue in the product is replaced by honest existing wording and named in the report.
- Reports actions go through `can()` in `apps/web/src/shell/permissions.ts` (add `reports.*` actions beside `analyses.*`).
- The state tests are `apps/web/src/pages/reports/ReportsLanding.states.test.tsx` (empty, loading, error, unavailable, no match) and `ReportsPages.dark.test.tsx`.
- No tabs, no cards, no Owner column.

## Out of scope

- Row menus, delete, rename.
- Counts or columns of later features beyond "—".

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No hex colour, no hand-written interactive element where `@helios/ui` has one, no custom CSS in a page (ui skill checks).
- Nothing committed; the report lists the files touched.
