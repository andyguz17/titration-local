# Ticket 02 · The virtualized table body takes a total and rows that have not arrived

Feature: `analysis-row-windows` · Epic: `03-tables-load-on-scroll` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md` (plain words, tokens never hex, same page in every state, the procedure for a fix in `@helios/ui` with its fidelity check)
- `packages/ui/README.md` ("List and detail", "Work on it", "Rules")
- `docs/design/modules/02-analysis/brief.md`: States "Rows arriving (A49)" and "Rows not loaded (A50)", Decision log v6, v9 and v13
- Artboards `docs/design/mockups/analysis/Rows-Loading.dc.html` and `Rows-Failed.dc.html` (the table rows; the data line under the table belongs to the application, ticket 04)
- `packages/ui/src/components/table/table.tsx` (`TableVirtualBody`, lines 144 to 216), `table.stories.tsx` (around line 668), `table.test.tsx`
- Every caller of `TableVirtualBody` (rule 2): `apps/web/src/pages/analyses/BlockOutputView.tsx`, `ViewDetail.tsx`

## Requirement

`TableVirtualBody` can draw a table whose rows arrive in windows, without the application holding every row:

- It accepts the number of rows of the whole table, separate from the rows it has been given, and sizes its scroll area for the whole table from the first render.
- For each row index it can be told one of three things: the row (drawn as today), "not arrived" or "not loaded".
- A row that has not arrived is drawn with a placeholder bar in every cell (the `.tn-skeleton` look of the design system, bars of varied widths, right-aligned in numeric columns as the cells would be), at the same row height, with no hover tone. A row that was not loaded is drawn with empty cells, at the same row height, with no hover tone.
- It tells its caller which row indexes are in view (first and last, including the overscan) whenever that changes, so the caller can ask for those rows. It does not fetch anything itself.
- Placeholder and empty rows are hidden from assistive technology as content (`aria-hidden` cells or an equivalent), and the body states it is busy (`aria-busy`) while any row in view has not arrived.
- Used as today, with all rows given and no total, it behaves exactly as today (the callers in `ViewDetail.tsx` and the present `BlockOutputView.tsx` do not change in this ticket).

Stories: one story each for rows arriving and rows not loaded, in the table's story file, drawn from A49 and A50.

## Acceptance

1. Given a total of 5,000 and only rows 0 to 499 supplied, the scroll area is as tall as 5,000 rows and no more than the rows in view plus overscan exist in the DOM (test).
2. Scrolled so that rows 2,000 onwards are in view and marked "not arrived", each visible row has one placeholder bar per column and the body reports `aria-busy="true"` (test).
3. The same rows marked "not loaded" have empty cells, no placeholder bars, and the body does not report busy (test).
4. When the rows in view change, the caller is told the first and last index in view; it is not told again while the range is unchanged (test).
5. When a row that had not arrived is supplied, it replaces its placeholder without the scroll position moving (test).
6. With the present props (all rows, no total) the rendered output is identical to before this ticket (the existing tests pass unchanged).
7. The two new stories exist and `pnpm --filter @helios/ui fidelity` passes.

## Constraints

- Tokens only, no hex; the placeholder is the design system's skeleton, not a new look.
- No fetching, no timers and no application types in `packages/ui`.
- No visible text is added by this component: the copy lives in the application's data line.
- The virtualization library stays `@tanstack/react-virtual`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The data line under the table, "Loading rows…", "Some rows could not be loaded." and Try again (ticket 04).
- Asking the service for rows (ticket 03).
- Any change in `apps/web`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass. The names of the tests for acceptance 1, 2, 4 and 5 contain the word "arrived"; the name of the test for acceptance 3 contains "not loaded" (the validation selects them by name).
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` are green.
- `packages/ui/README.md` ("List and detail") describes the new props.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
