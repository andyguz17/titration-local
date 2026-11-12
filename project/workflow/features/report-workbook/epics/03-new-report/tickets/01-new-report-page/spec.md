# Ticket 01 · New report in two steps

Feature: `report-workbook` · Epic: `03-new-report` · Size: M · Depends on: `02-library/02-library-page`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/report-workbook/brief.md` (Decisions, API contract)
- `docs/modules/03-report/report-workbook/brief.md` (where it disagrees with the feature brief, the feature brief wins)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/` ADR 0012, 0013, 0015
- `docs/design/modules/03-report/brief.md` v3 (walkthrough, States, Decision log)
- `apps/web/README.md`
- `docs/design/mockups/report/`: `Create.dc.html`, `Create-No-Analysis.dc.html`, `Create-No-Run.dc.html`, `Create-Empty.dc.html`
- `apps/web/src/pages/analyses/NewAnalysis.tsx`, `NewAnalysisList.tsx`, `TemplateDetail.tsx`, `SetItUpForm.tsx`, `NewAnalysis.test.tsx`
- `packages/ui/src/components/`: `list-detail`, `item`, `form-controls`, `empty`

## Requirement

The page `/reports/new` as the artboards draw it. Left: "Templates" with Executive briefing ("Ready · 4 sections, about two pages") selected and the templates whose availability is later shown disabled with "Later release"; "Without a template" with Copy an earlier report and Start empty, both disabled with "Later release". Right: the template's name, what it is for, its four sections with intent and the outputs each needs, then "Set it up": "1 · Analysis the numbers come from" lists the published analyses (name, folder, version) with the hint "Only published analyses. Others appear when they are published."; "2 · Its run" lists the finished runs of the chosen analysis named by when they ran, with trigger and data as of, newest first and preselected; Title; Approver disabled showing "Later release" with the hint "Approval arrives in a later release"; Create report. Create is enabled once an analysis, a run and a non-blank title are set; it creates the report and opens `/reports/:id/editor`. States: no published analysis ("No published analysis yet. Publish one in Analyses to start a report." in step 1, "Choose an analysis first." in step 2); the chosen analysis has no run ("This analysis has no runs yet. Run it in Analyses, then come back."); in both Create is disabled with "Needs a published analysis and one of its runs"; lists load with skeletons in place; a list that fails to load says so in place with Retry; a failed Create keeps the form and says so with Retry.

## Acceptance

Observable statements; the validator checks them from the outside, once the whole feature is implemented.

1. The page lists the templates of the service: Executive briefing selectable, the others disabled with "Later release"; Copy an earlier report and Start empty disabled with "Later release".
2. Step 1 lists published analyses only; choosing one fills step 2 with its finished runs, the newest preselected, each with its data as of.
3. Approver is disabled and shows "Later release".
4. Create report is disabled until an analysis, a run and a title are set; with them it creates the report and opens its Editor.
5. An analysis without runs shows the no-runs line in step 2 and Create stays disabled with its reason.
6. With no published analysis step 1 shows the no-analysis line.
7. A double press on Create creates one report (one `Idempotency-Key` per form).

## Constraints

- The feature brief (Decisions, API contract) binds: nothing is seeded; no report, analysis or run is inserted by a migration, a fixture loaded at start or sample code.
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Plan, Organization, data as of; never chat, tenant, import or sync.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- A control of a later feature is rendered in its place, disabled, with the word "Later" (a choice in a list reads "Later release"); it never opens anything.
- Build only what the artboards draw; an undrawn state is reported as BLOCKED, never decided in code. Artboard copy that would be untrue in the product is replaced by honest existing wording and named in the report.
- Reports actions go through `can()` in `apps/web/src/shell/permissions.ts` (add `reports.*` actions beside `analyses.*`).
- State tests in `apps/web/src/pages/reports/NewReport.test.tsx` cover: no published analysis, no run, loading, a list error, a failed Create, and the disabled later controls.

## Out of scope

- Copy an earlier report, Start empty, other templates.
- Choosing or storing an approver.
- The Editor itself (epic 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No hex colour, no hand-written interactive element where `@helios/ui` has one, no custom CSS in a page (ui skill checks).
- Nothing committed; the report lists the files touched.
