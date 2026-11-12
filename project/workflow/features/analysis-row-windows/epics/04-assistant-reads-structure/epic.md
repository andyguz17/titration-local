# Epic 04 · The Assistant reads structure

Feature: `analysis-row-windows` · Status: see `state.json`

## Goal

When the Assistant reads an analysis or a run it receives, for each table, its columns, how many rows it has, whether it was cut and a sample of 30 rows. It never receives a whole table, and when a block it ran produced a cut table it is told so.

## Why this is one testable unit

A person asks the Assistant about a long table in the Conversation and sees that it answers with the right count and the first rows; the tool results are visible in the trace line and their size in the service's tests.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-row-windows up
```

Open: `http://localhost:5374/analyses/tests-pending-at-discharge`. Ready when: the Editor shows the block list and the Assistant dock answers.

## Scenarios

### S1 · The Assistant describes a long table without reading it all

- Given: block 2 was run with a query that produces 5,000 numbered rows (the command is in the validation of ticket `03-tables-load-on-scroll/04-three-pages-and-copy`).
- When: you ask the Assistant in the Conversation "How many rows does block 2 have in its last run, and what are its columns?"
- Then: it answers 5,000 rows and names the columns `i` and `doubled`; it does not list hundreds of rows.

### S2 · The Assistant says a result was cut

- Given: the Editor on Tests Pending at Discharge.
- When: you ask the Assistant to run block 2 after block 2 was given a query of more than 100,000 rows.
- Then: its line reads "Ran block 2 · more than 100,000 rows" and its answer says the table shows only the first 100,000.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-mcp-table-sample` | M | `03-tables-load-on-scroll/01-first-window-in-documents` | The MCP tools hand over a 30-row sample of each table with its counts |
| `02-client-tool-cut` | S | `03-tables-load-on-scroll/04-three-pages-and-copy` | The page's run tools tell the Assistant when a table was cut |
