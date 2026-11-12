# Epic 03 · Run result sample

Feature: `assistant-context-and-tools` · Status: see `state.json`

## Goal

When the Assistant runs a block or the whole analysis it receives, for a table result, the column names, the real row total and a small sample of rows. With that it can check that a query worked and has the expected shape, and describe a small result with its numbers. For a large table it says how many rows it read and proposes a block that aggregates instead of drawing conclusions from a cut table. The table the person sees does not change (issue #43).

## Why this is one testable unit

The entry point is the Assistant dock on an analysis Editor. A person asks the Assistant to run a block and compares the numbers in its answer with the table on the page.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-context-and-tools up
```

Open: http://localhost:5374/analyses. Ready when: the list shows at least one analysis and `curl http://localhost:3200/health` answers 200.

## Scenarios

### S1 · The Assistant reads a small result

- Given: an analysis Editor is open and block N is a query whose table has at most 30 rows (for example a weekly rate)
- When: the person sends "Run block N and tell me what it shows"
- Then: the step line reads "Ran block N · ok" with the row count; the answer quotes at least two values that appear in block N's table and says how they move; it does not say it only received the row count or send the person to the Editor to read the values

### S2 · The Assistant is honest about a large result

- Given: the same Editor and a query block whose table has more than 30 rows (if none exists, ask "Add a query block that lists 200 rows of any view and run it" and accept)
- When: the person sends "Run block K and tell me what it shows"
- Then: the answer says it read only part of the rows (the number read and the total), describes columns and shape, and offers a block that aggregates; it draws no conclusion about the whole table

### S3 · Running the analysis gives the same sample per block

- Given: the same Editor
- When: the person sends "Run the analysis and tell me in one line per block what each shows"
- Then: every query block with a small table is described with values from its table

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-run-tools-return-sample` | M | none | `run_block` and `run_analysis` return columns, sample, total and a truncation mark for tables |
| `02-sample-instructions-and-roadmap` | S | `03-run-result-sample/01-run-tools-return-sample` | Instructions and skills say what the sample is for; the #43 line of ROADMAP moves |
