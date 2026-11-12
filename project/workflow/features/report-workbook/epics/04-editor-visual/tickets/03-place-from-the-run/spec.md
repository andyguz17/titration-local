# Ticket 03 · Placing numbers, tables and figures from the run

Feature: `report-workbook` · Epic: `04-editor-visual` · Size: L · Depends on: `04-editor-visual/02-section-writing`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/report-workbook/brief.md` (Decisions, API contract)
- `docs/modules/03-report/report-workbook/brief.md` (where it disagrees with the feature brief, the feature brief wins)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/` ADR 0012, 0013, 0015
- `docs/design/modules/03-report/brief.md` v3 (walkthrough, States, Decision log)
- `apps/web/README.md`
- `docs/design/mockups/report/`: `Editor-Pick.dc.html`, `Editor.dc.html`
- `docs/design/modules/03-report/brief.md` walkthrough point 5 and Decision log (2026-11-11, items 1 and 7)
- `packages/ui/src/components/`: `value-chip`, `source-line`, `figure`, `table`; `apps/web/src/pages/analyses/BlockOutputView.tsx`, `SelectableChart.tsx` (how a run's table and chart are drawn)

## Requirement

Numbers are never typed: they are picked. Typing `=` in the text, or pressing Insert › Number, switches the left list to From the run showing only the numbers, with the cursor in its search box ("Search the numbers of the run"); Insert › Table shows only the tables and Insert › Figure only the figures. Arrow keys move, Enter or a click picks, Esc cancels; after either the list goes back to Sections and the cursor returns to the text (a cancelled `=` leaves the typed `=` as text). A picked number is placed at the cursor as a value chip: its value, dotted-underlined, stored in the source as `{{ref}}`. Selecting a placed number opens a quiet strip under its paragraph: the value, its title, "output <name> · <analysis name> <version> · run <when> · data as of <date>" and "Open the analysis"; selecting elsewhere closes it. A picked table is placed as its own block at full width with its title and under it the source line ("Table <n> · from <output> · <analysis> <version> · run <when> · data as of <date>"), stored as a `::table <output>` line; a figure likewise, drawn with the chart of the run output, stored as `::figure <output>`. Removing a chip or a block with the keyboard removes it from the source. A digit typed by hand stays plain text. In From the run, an item that is placed says how often it is used. The Sources appendix shows what the service writes for it. If the outputs cannot be loaded the list says so in place with Retry.

## Acceptance

Observable statements; the validator checks them from the outside, once the whole feature is implemented.

1. Typing `=` switches the list to From the run with only numbers and the cursor in its search; picking one puts its value in the text, dotted-underlined, and the list is back on Sections.
2. The saved source holds that number as `{{ref}}` and the value on screen equals the run's value.
3. Selecting the placed number shows the strip with its output, the analysis and version, the run and data as of, and "Open the analysis", which opens the analysis.
4. Esc after `=` returns to Sections and leaves `=` in the text.
5. Insert › Table lists only tables; picking one shows the table at full width with a source line under it, and the source holds `::table <output>`.
6. Insert › Figure does the same for a figure, drawn as a chart.
7. After a reload the number, the table and the figure are still there; the section row counts them; the Sources section lists their outputs.
8. A typed digit is not underlined and creates no binding.

## Constraints

- The feature brief (Decisions, API contract) binds: nothing is seeded; no report, analysis or run is inserted by a migration, a fixture loaded at start or sample code.
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Plan, Organization, data as of; never chat, tenant, import or sync.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- A control of a later feature is rendered in its place, disabled, with the word "Later" (a choice in a list reads "Later release"); it never opens anything.
- Build only what the artboards draw; an undrawn state is reported as BLOCKED, never decided in code. Artboard copy that would be untrue in the product is replaced by honest existing wording and named in the report.
- Reports actions go through `can()` in `apps/web/src/shell/permissions.ts` (add `reports.*` actions beside `analyses.*`).
- No popover, menu or palette for the pick: only the From the run list (decision 3).
- The value shown is the one the service returns for the binding; the web never formats or computes a number of its own.
- Tests: `apps/web/src/pages/reports/PlaceFromTheRun.test.tsx` (the list switch for `=` and each Insert, Esc, the strip, removal, the outputs error).

## Out of scope

- A cell of a table as a number; choosing rows or columns; figure settings; Replace (pending row 191).
- Key numbers (pending row 189).
- "Change the source" and "Ask about it" in the strip: not drawn in this release; the strip offers "Open the analysis" only.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No hex colour, no hand-written interactive element where `@helios/ui` has one, no custom CSS in a page (ui skill checks).
- Nothing committed; the report lists the files touched.
