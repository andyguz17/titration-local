# Ticket 01 · The Document view

Feature: `report-workbook` · Epic: `06-document` · Size: M · Depends on: `04-editor-visual/03-place-from-the-run`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/report-workbook/brief.md` (Decisions, API contract)
- `docs/modules/03-report/report-workbook/brief.md` (where it disagrees with the feature brief, the feature brief wins)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/` ADR 0012, 0013, 0015
- `docs/design/modules/03-report/brief.md` v3 (walkthrough, States, Decision log)
- `apps/web/README.md`
- `docs/design/mockups/report/`: `Document.dc.html`
- `docs/design/modules/03-report/brief.md` walkthrough point 7, pattern 5 (reading layout)
- `packages/ui/src/components/document-view/`, `packages/ui/src/screens/report-document.screen.tsx` (the target)
- `apps/web/src/pages/analyses/AnalysisDocument.tsx`, `AnalysisDocumentPage.tsx`, `AnalysisDocumentView.test.tsx`
- `docs/modules/03-report/README.md`, `ROADMAP.md` (the Report workbook line and "Last updated")

## Requirement

The view `/reports/:id/document` inside the report frame. Left: the index "Sections" with every section, the one in view marked, each a link that scrolls to it. Right: the report title, a stamp line ("Version 1.0.0 · draft"), then each section with its title and its text at reading width, placed numbers as plain text with the value of the run, tables and figures at full width with their source line, and the Sources appendix last. An empty section shows the template's intent in grey. In a draft each section title has an "Edit" link that opens the Editor on that section. No comment or Conversation marks. `/reports/:id` opens the Editor for a draft and the Document for any other status. Loading shows skeletons; an unknown report shows not found. Also in this ticket, because it is the last of the feature: `docs/modules/03-report/report-workbook/brief.md` and its row in `docs/modules/03-report/README.md` are brought in line with what was built (no seed, no viewer scenario, Approver later, `=` through From the run), and the Report workbook line of `ROADMAP.md` moves to Now with the "Last updated" line.

## Acceptance

Observable statements; the validator checks them from the outside, once the whole feature is implemented.

1. The Document lists every section in the index and shows them in order with their text.
2. A written section shows its sentence with the value of its placed number; a placed table is wider than the text column and has its source line.
3. An empty section shows its intent in grey; the Sources appendix names the analysis and run.
4. Edit next to a section title opens `/reports/:id/editor` with that section selected.
5. No comment or Conversation mark is shown.
6. The view renders in dark.
7. The feature brief no longer asks for a seeded report or a viewer, and `ROADMAP.md` lists the report workbook under Now.

## Constraints

- The feature brief (Decisions, API contract) binds: nothing is seeded; no report, analysis or run is inserted by a migration, a fixture loaded at start or sample code.
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Plan, Organization, data as of; never chat, tenant, import or sync.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- A control of a later feature is rendered in its place, disabled, with the word "Later" (a choice in a list reads "Later release"); it never opens anything.
- Build only what the artboards draw; an undrawn state is reported as BLOCKED, never decided in code. Artboard copy that would be untrue in the product is replaced by honest existing wording and named in the report.
- Reports actions go through `can()` in `apps/web/src/shell/permissions.ts` (add `reports.*` actions beside `analyses.*`).
- Tests: `apps/web/src/pages/reports/ReportDocument.test.tsx` and the dark case in `ReportsPages.dark.test.tsx`.
- The feature brief's `Status:` line is set by the committer, not here.

## Out of scope

- Selection, comments, Ask on a selection.
- Export, print styles.
- The stamp of an approved report.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No hex colour, no hand-written interactive element where `@helios/ui` has one, no custom CSS in a page (ui skill checks).
- Nothing committed; the report lists the files touched.
