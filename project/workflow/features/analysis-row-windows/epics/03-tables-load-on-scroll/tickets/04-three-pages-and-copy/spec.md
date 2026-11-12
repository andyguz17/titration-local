# Ticket 04 · Editor, Document and Runs detail load rows on scroll and say what the table holds

Feature: `analysis-row-windows` · Epic: `03-tables-load-on-scroll` · Size: M · Depends on: `03-tables-load-on-scroll/01-first-window-in-documents`, `03-tables-load-on-scroll/02-virtual-body-windows`, `03-tables-load-on-scroll/03-row-windows-store`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`: States "Rows arriving (A49)", "Rows not loaded (A50)", "Over the row limit (A51)"; Decision log v6 (the data line and which part scrolls), v9 (the 28rem box), v13
- Artboards `docs/design/mockups/analysis/Rows-Loading.dc.html`, `Rows-Failed.dc.html`, `Rows-Limit.dc.html` (the data line under the table; the artboards' "· 2.4 s" is not part of the application's table foot and is not added)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-row-windows/brief.md` (decisions 4, 5, 6, 7, 10)
- `apps/web/src/pages/analyses/BlockOutputView.tsx` (`RowsTable`, `TableOutput` lines 67 to 79, `OutputResult`, `OutputWithSource`, `BlockOutputView`), its callers `BlockDetail.tsx`, `AnalysisDocument.tsx`, `RunDetail.tsx` (`toOutput`)
- `apps/web/src/pages/analyses/blocks.ts` (`plural`, `outputsLine`, `resultLine`, `stepLine`), `run-progress.ts`
- `apps/web/README.md` (the dated note on `RowsTable` and the data line, line 47)
- Tests: `AnalysisBlocks.test.tsx`, `AnalysisDocumentView.test.tsx`, `AnalysisRun.test.tsx`, `AnalysisRuns.test.tsx`, `blocks.test.ts`

## Requirement

Every stored result table in the Editor (block detail), the Document and Runs detail draws through the windowed `TableVirtualBody` and the row windows of the store:

- The table is as tall as its `storedRows` from the first paint. As the person scrolls, the rows in view are asked for; rows that have not arrived are placeholder rows; rows whose window failed are empty rows.
- In Runs detail the windows are asked for the run on screen; in the Editor and the Document for the run of the block's result.
- When a newer result replaces the one on screen, the table shows the new first rows from the top.

The table foot (the data line), one place for the three pages. Numbers use the existing number format:

| Table | Line |
|---|---|
| Not cut | `5,000 rows` |
| Cut, total known (a compute table) | `1,240,000 rows · showing the first 100,000` |
| Cut, total not known (a query table) | `More than 100,000 rows · showing the first 100,000` |
| While any window is being requested | the line above, then ` · ` a spinner and `Loading rows…` |
| While any window is marked failed | the line above, then ` · ` `Some rows could not be loaded.` and a `Try again` button |

- "showing the first M" always uses `storedRows`; the count uses `totalRows`. The foot never uses the number of rows the browser holds.
- A failed window takes precedence over a loading one in the line; Try again asks for the failed windows of that table and the line then shows `Loading rows…`.
- The spinner is the design system's; `Loading rows…` is announced politely to assistive technology (`aria-live="polite"` or the existing status pattern of the page).
- The block row in the Editor's list and the run progress line (`outputsLine`, `resultLine`, `stepLine`) read `More than 100,000 rows` for a cut query table and are unchanged otherwise.

`ViewDetail.tsx` (view sample rows) is not changed.

## Acceptance

1. On the running stack, with block 2 of Tests Pending at Discharge holding 5,000 numbered rows: the Editor's block 2 shows `5,000 rows` under the table on arrival; the browser has requested no `/rows` address yet; fewer than 200 table rows exist in the DOM.
2. Scrolling the table to its middle makes the browser request `/rows?offset=2000&limit=500` or `offset=2500` once, and a row with the number of that region (between 2,000 and 3,000) becomes visible; scrolling to the end shows the row `5000`.
3. With requests to `/rows` failing, scrolling to rows that have not arrived shows `Some rows could not be loaded.` and a `Try again` button in the line under the table, and no number in those rows. With requests working again, pressing `Try again` shows the rows and the line returns to `5,000 rows`.
4. The Document of the same analysis and the Runs detail of that run show the same table with `5,000 rows`, and scrolling it there requests `/rows` for the same run id.
5. With block 2 holding a query result of more than 100,000 rows: the line reads `More than 100,000 rows · showing the first 100,000` and the block's row in the list reads `More than 100,000 rows`.
6. Component tests cover: placeholder rows and `Loading rows…` while a window is in flight; the failed line and Try again; the three count lines of the table above; the block row text for a cut query table.
7. The seeded tables of a few rows look and read exactly as before.

## Constraints

- Copy exactly as written above, sentence case, the ellipsis character `…`; vocabulary of AGENTS.md rule 9.
- Same page in every state: the table keeps its height and the foot keeps its place while rows arrive or fail (ui skill).
- Library parts only: no hand-rolled `<table>` or `<button>`, no hex colours; a gap in a component is fixed in `packages/ui`, stated in the report.
- Pages read the store; they never call the HTTP client or the service layer.
- No automatic retry.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Assistant's client tools (ticket `04-assistant-reads-structure/02-client-tool-cut`).
- Sorting, filtering, searching, copying rows.
- Changing which container scrolls (decided in brief v6 and v9).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green; the ui skill's grep for hex colours and hand-rolled elements is clean.
- `apps/web/README.md`: the dated note on `RowsTable` is replaced by what is true now, with today's date.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
