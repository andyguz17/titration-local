# Ticket 02 · Block outputs use the virtual rows

Feature: `frame-scroll` · Epic: `03-rows-virtualized` · Size: S · Depends on: `03-rows-virtualized/01-ui-virtual-rows`, `02-frame-scroll/02-web-frame-height`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 15)
- `.agents/skills/ui/SKILL.md`
- `apps/web/README.md`
- `docs/design/modules/02-analysis/brief.md`, point 4 (data line `3,917 rows · 0.8 s`) and Decision log row `2026-11-05 | v5`
- `apps/web/src/pages/analyses/BlockOutputView.tsx` (`RowsTable`, `TableOutput` with `formatNumber(totalRows) rows` and `showing the first N`), `ViewDetail.tsx` / `ViewRows.tsx` (view sample rows), `RunDetail.tsx` (`OutputResult`), `AnalysisDocument.tsx` (`OutputWithSource`), `BlockDetail.tsx` as left by ticket 02/02
- `apps/web/src/pages/analyses/AnalysisBlocks.test.tsx` (fixture `totalRows: 3917`; "says showing the first rows when the table holds fewer than its total")
- `packages/ui` `Table*` as left by ticket 03/01

## Requirement

`RowsTable` renders through the virtual body of `Table` in scroll mode, so every place that draws result rows (Editor block output, Document section, Runs detail, view sample rows) draws only the rows in view. The data line under a table reads `N rows` (formatted, `3,000 rows`); `showing the first M` appears only when the service sent fewer rows than `totalRows` (a truncated compute table), exactly as today. Nothing else about the output changes: same columns, same cell formatting, same `TableFoot`, same stale and running fades.

Tests: `AnalysisBlocks.test.tsx` keeps its expectations; one test renders a block result with 2,000 rows and asserts that fewer than 100 row elements exist and that the data line reads `2,000 rows`; one test for the Document section with the same fixture.

A dated line in `apps/web/README.md` only if the README describes block outputs (otherwise none).

## Acceptance

1. Given a query block whose result has 3,000 rows, when shown in the Editor, then the data line reads `3,000 rows`, no `showing the first` text, and the table's body holds fewer than 100 row elements.
2. Given that output, when the table container is scrolled to its end, then the last row is shown, the column headers are still at the top of the container, and the page itself has nothing to scroll.
3. Given a result of 12 rows, when shown, then 12 row elements exist and the data line reads `12 rows`.
4. Given the Document view with that block in the document, when shown, then its table also holds fewer than 100 row elements and scrolls inside the reading column.
5. Given a compute table with `totalRows` greater than the rows sent, when shown, then the data line reads `N rows · showing the first M` (unit test).
6. `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.

## Constraints

- No custom CSS in the app; the virtual table comes from `@helios/ui`. If something is missing there, fix it in `packages/ui` and say so in the report.
- Vocabulary: `rows`, `data line`; never "records".
- The service, the stores and the payload are untouched.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any cap on rows (decision 1: none in the UI).
- Windowed fetching (#116).
- Charts and other outputs.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
