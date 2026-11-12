# Epic 03 · Tables load on scroll

Feature: `analysis-row-windows` · Status: see `state.json`

## Goal

Opening an analysis, editing a block or following a run moves only the first rows of each table. In the Editor, the Document and Runs detail a long table opens at once, shows its whole count, and loads further rows by itself as the person scrolls. While rows arrive the person sees placeholder rows and "Loading rows…"; when a group of rows fails, "Some rows could not be loaded." with Try again; a query over the limit reads "More than 100,000 rows · showing the first 100,000".

## Why this is one testable unit

A person verifies it in the browser with one long table: scroll, watch rows appear, cut the network, press Try again. The size of what travels is visible with one `curl`.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-row-windows up
```

Open: `http://localhost:5374/analyses/tests-pending-at-discharge`. Ready when: the Editor shows the block list of Tests Pending at Discharge.

## Scenarios

### S1 · A long table opens with its count and loads as you scroll

- Given: block 2 was run with a query that produces 5,000 numbered rows (the validation of ticket 04 gives the command), and the Editor shows block 2.
- When: you scroll the table to its middle, then to its end.
- Then: the line under the table reads "5,000 rows" from the start; for a moment the rows are grey bars and the line adds "Loading rows…"; then the rows show their numbers, and the last row reads 5000. The same happens in the Document and in Runs detail for that run.

### S2 · Rows that do not arrive

- Given: the same table, and the network turned off in the browser's developer tools (Offline).
- When: you scroll to rows that have not arrived.
- Then: those rows stay empty and the line reads "Some rows could not be loaded." with a Try again button. Turn the network on and press Try again: the rows appear and the line returns to "5,000 rows".

### S3 · A query over the limit

- Given: block 2 was run with a query that produces 100,500 rows.
- When: you open block 2 in the Editor.
- Then: the line under the table reads "More than 100,000 rows · showing the first 100,000", and the block's row in the list reads "More than 100,000 rows". The CSV download of that table from Runs detail has 100,000 rows.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-first-window-in-documents` | M | `01-rows-route/01-read-output-rows`, `02-cut-tables/01-detect-and-flag` | The analysis and the run carry the first window of each table |
| `02-virtual-body-windows` | M | none | `TableVirtualBody` with a total, rows not yet loaded and their two looks |
| `03-row-windows-store` | M | `01-rows-route/01-read-output-rows` | The web asks for windows, keeps them, marks a failed one and tries it again |
| `04-three-pages-and-copy` | M | tickets 01, 02, 03 of this epic | Editor, Document and Runs detail use the windows; the data line copy |
