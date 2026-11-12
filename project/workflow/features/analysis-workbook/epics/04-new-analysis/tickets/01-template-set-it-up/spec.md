# Ticket 01 · New analysis page and the template

Feature: `analysis-workbook` · Epic: `04-new-analysis` · Size: M · Depends on: `03-editor/02-blocks-and-outputs`, `02-library/02-library-page`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 2, "Patterns fixed here" 8 (every step of a flow has a visible place)
- `docs/design/mockups/analysis/Create.dc.html` (the page), `Create-First.dc.html` (where it lands)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-workbook/brief.md`, section Contract (`CreateAnalysisFromTemplate`, the TPAD template, service lines), Decision 6
- `apps/web/src/pages/analyses/`, `apps/web/src/stores/analyses.ts`, `apps/web/src/services/analyses/index.ts`, `apps/web/src/shell/router.tsx`
- `packages/ui/src/components/list-detail/`, `field/` or the form parts the skill maps, `tabs/segmented.tsx`

## Requirement

`/analyses/new` as drawn in `Create.dc.html`:

- Head as drawn. Left list: the label "Templates 1 ready"; the rows: Tests Pending at Discharge (selectable, selected by default) and the four templates the artboard names, each with the tag "Later release", rendered as drawn but not selectable (`aria-disabled`, no action); then the section "Without a template" with the row "Start from the data" (selectable; its detail arrives with ticket 02, render the row and an empty detail now). "Describe it to the Assistant" is absent (`analysis-plans`).
- Right, for the template: the title, the line "Template by Titration · v1.3 · used by 14 organizations", the sections "What it answers", "What it measures" and "Data it needs" with the artboard's text, and the "Set it up" form: Name (text, default "Tests Pending at Discharge"), Period (a select with "Q3 2026 · Jul 1 – Sep 30" selected and the other quarters of 2026 as options: Q1, Q2, Q4 with their dates), Service line (a select: All, then the seven names), and the button "Set it up".
- Set it up calls the store's `createFromTemplate` (which calls the service with `template: "tpad"`, the title, the period dates and `all` or the name), then navigates to `/analyses/<id>/editor` with block 1 selected. The button is busy during the call; the service's validation messages show under the field they concern (name blank: "Name is required").
- The library's New analysis button and the empty folder's button lead here; the page's Back (the drawn link or the sidebar) returns to the library.

## Acceptance

1. Given `/analyses/new`, then Templates shows "1 ready", Tests Pending at Discharge selected, four rows tagged "Later release" that do not react to a click, and "Start from the data" under "Without a template"; no "Describe it" entry.
2. Given the template detail, then the sections and the form with the defaults as above.
3. Given Set it up with the defaults, then the Editor opens with the Draft badge, the title "Tests Pending at Discharge", eight blocks, block 1 "Pending tests in the period" a query out of the Document with meta "Not run yet" and selected; the views line reads "Period Jul 1 – Sep 30, 2026 · Service line All · Data as of 2026-10-06 04:12".
4. Given the name cleared and Set it up, then "Name is required" under the field and no navigation.
5. Given Service line "Cardiology" and the name "Cardiology pending tests", then the created analysis's views line reads "Service line Cardiology" and Unsorted in the library lists it first.

## Constraints

- Build only what `Create.dc.html` draws; the four later-release names come from the artboard.
- Forms with real `<label>` and `<input>`/`<select>` through `@helios/ui` parts; no modal.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Start from the data (ticket 02); Describe it to the Assistant; choosing other templates.
- Editing period or service line after creation (`analysis-runs`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: page tests for the list, the disabled rows, the form defaults, the validation message and the navigation after creation (mocked store).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
