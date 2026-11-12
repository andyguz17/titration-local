# Epic 03 · Rows virtualized

Feature: `frame-scroll` · Status: see `state.json`

## Goal

A query block with thousands of rows keeps the page responsive: only the rows in view (plus a small margin) exist on the page, every row is reachable by scrolling the output, the column headers stay at the top, and the data line reads `3,000 rows` with no cap shown. The same table serves the Editor, the Document, the Runs detail and the view sample rows. The service is unchanged: it still stores up to 100,000 rows (`AnalysisRuns__MaxOutputRows`); serving them in windows is #116.

## Why this is one testable unit

A person runs a query that returns 3,000 rows, sees the page answer at once, scrolls to the last row and reads the data line. The number of row elements on the page (a few dozen) is observable with the browser tools.

## Start

Same stack as epic 02 (`start_stack.py` in this folder; ready when `http://localhost:5194` answers 200 and `/health` contains `"database":"available"`). Open the first analysis, its Editor.

## Scenarios

### S1 · Three thousand rows do not freeze the page

- Given: the Editor with a Query block whose code is `SELECT a.* FROM <view> a, <view> b LIMIT 3000` (`<view>` is the first name under the Data tab)
- When: the person clicks `Run block` and waits for the result
- Then: the data line reads `3,000 rows`; the page responds at once (the `Hide code` / `Show code` toggle reacts within a second); the table shows the first rows under their column headers.

### S2 · Every row is reachable; only the visible ones exist

- Given: the result of S1
- When: the person scrolls the output to the end
- Then: the last rows of the result are shown, the column headers are still at the top of the output, the data line still reads `3,000 rows`; at any moment the page holds fewer than 100 row elements for that table.

### S3 · Small results look as today

- Given: a Query block with `LIMIT 12`
- When: it runs
- Then: the twelve rows show at once, no empty space below the twelfth row inside the table, the data line reads `12 rows`.

### S4 · Document, Runs and the view sample rows use the same table

- Given: the analysis of S1 with the block in the Document
- When: the person opens Document, then Runs and the latest run's detail, then the Data tab and a view
- Then: each table shows rows under their headers and scrolls inside its region; no page scroll; the Document's table also holds fewer than 100 row elements.

### S5 · A truncated compute table still says so

- Given: a compute block whose table the service truncated (`truncated: true`, `totalRows` greater than the rows kept)
- When: it is shown
- Then: the data line reads `N rows · showing the first M` as today (this is a unit-test scenario; no seeded data produces it).

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-ui-virtual-rows` | L | `02-frame-scroll/01-ui-list-detail-scroll` | `Table` renders only the rows in view (`@tanstack/react-virtual`), header sticky, scroll mode |
| `02-web-block-output` | S | `03-rows-virtualized/01-ui-virtual-rows`, `02-frame-scroll/02-web-frame-height` | `RowsTable` uses the virtual rows everywhere; data line `N rows` |
