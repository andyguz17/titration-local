# Ticket 01 · The report frame and the Sections list

Feature: `report-workbook` · Epic: `04-editor-visual` · Size: M · Depends on: `03-new-report/01-new-report-page`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/report-workbook/brief.md` (Decisions, API contract)
- `docs/modules/03-report/report-workbook/brief.md` (where it disagrees with the feature brief, the feature brief wins)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/` ADR 0012, 0013, 0015
- `docs/design/modules/03-report/brief.md` v3 (walkthrough, States, Decision log)
- `apps/web/README.md`
- `docs/design/mockups/report/`: `Create-Empty.dc.html`, `Editor.dc.html`
- `apps/web/src/pages/analyses/AnalysisDefaultPage.tsx`, `AnalysisPage.tsx`, `AnalysisFrame.tsx`, `AnalysisScaffold.tsx`, `AnalysisHead.tsx`, `AnalysisViewsLine.tsx`, `BlockList.tsx`, `AnalysisViewsLine.test.tsx`
- `packages/ui/src/components/`: `page-head`, `views-line`, `list-detail`, `tabs/segmented.tsx`, `lifecycle-badge`

## Requirement

The frame every view of a report shares, and the Editor's left column. Head: "‹ Reports", the title, a lede ("Executive briefing · version 1.0.0"), the lifecycle badge, Ask, and Save version and Send for review disabled with "Later". Under it the views as a segmented control: Editor and Document work; Comments and History are disabled with "Later". The views line reads "Numbers from <analysis name> <version> · run <when it ran> · data as of <date>", the analysis name linking to that analysis. The Editor is list and detail: on the left the segmented control Sections | From the run; Sections lists the sections in order (number, kind, title, and "Empty · needs <N> numbers" or "Empty · needs <N> outputs" from the template's needs, or what it holds once written: "<N> numbers · <N> tables · <N> figures"; the appendix "Sources" reads "Written by Titration" or "Written when numbers are added"), then Add section and Ask to add disabled with "Later". From the run lists what the run offers grouped Numbers, Tables, Figures (title and, for a number, its value; whether it is used) under the run row (analysis, when it ran, version), with a search box above. On the right the selected section: its label ("1 · Section"), title, previous and next, Visual | Source in the head, Draft with assistant disabled with "Later"; an empty section shows the template's intent in grey ("not part of the report") and a Write it button that puts the cursor in the text. Loading shows skeletons in place; an unknown report shows not found; service unavailable keeps the loaded report readable with the notice in the head.

## Acceptance

Observable statements; the validator checks them from the outside, once the whole feature is implemented.

1. A new report's Editor shows the title, "Draft", "1.0.0", and the views line with the analysis name, the run and its data as of.
2. Sections lists four sections that read "Empty" with what each needs and the Sources appendix; selecting a section shows it on the right with its intent in grey.
3. From the run lists the numbers, tables and figures of the report's run with a search box; searching narrows the list.
4. Comments, History, Save version, Send for review, Draft with assistant, Add section and Ask to add are disabled and read "Later".
5. The Document entry of the views opens `/reports/:id/document`; the analysis name in the views line opens that analysis.
6. The page renders in dark as in light.

## Constraints

- The feature brief (Decisions, API contract) binds: nothing is seeded; no report, analysis or run is inserted by a migration, a fixture loaded at start or sample code.
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Plan, Organization, data as of; never chat, tenant, import or sync.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- A control of a later feature is rendered in its place, disabled, with the word "Later" (a choice in a list reads "Later release"); it never opens anything.
- Build only what the artboards draw; an undrawn state is reported as BLOCKED, never decided in code. Artboard copy that would be untrue in the product is replaced by honest existing wording and named in the report.
- Reports actions go through `can()` in `apps/web/src/shell/permissions.ts` (add `reports.*` actions beside `analyses.*`).
- The text area of the section, the toolbar and placing belong to tickets 02 and 03; this ticket leaves the slot where they mount.
- Tests: `apps/web/src/pages/reports/ReportFrame.test.tsx` and the dark case in `ReportsPages.dark.test.tsx`.

## Out of scope

- Writing, saving, placing (tickets 02, 03).
- The Source view (epic 05) and the Document (epic 06).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No hex colour, no hand-written interactive element where `@helios/ui` has one, no custom CSS in a page (ui skill checks).
- Nothing committed; the report lists the files touched.
