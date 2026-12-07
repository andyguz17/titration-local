# Epic 04 · A summary per column with every calculation result

Feature: `hfs-native-sql-run` · Status: see `state.json`

## Goal

When the Assistant reads the result of a calculation it gets, besides the row count and the first 50 rows, a summary of every column worked out over all the rows: how many are empty, how many values are distinct, the lowest and highest, the mean of numbers and the most common values of text. A result longer than 50 rows is no longer seen as an arbitrary slice.

## Why this is one testable unit

A person writes a calculation that answers 500 known rows, asks for it, reads the result with `curl` and with the tool `titration_run_calculation`, and compares the summary with numbers they can work out by hand.

## Start

```sh
Hfs__Image=hfs Hfs__ImageTag=local python3 /home/andres/Helios/titration/.claude/workflow/stack.py hfs-native-sql-run up
```

Open: http://localhost:5374. Ready when: the Shell shows.

## Scenarios

### S1 · The summary covers every row

- Given: a page analysis with a Python calculation that answers 500 rows, a number column `i` from 0 to 499 and a text column `g` that is `a` in 300 rows, `b` in 150 and empty in 50
- When: the calculation is asked for and its result is read from titration
- Then: the summary of `i` says lowest 0, highest 499, mean 249.5, 500 distinct, none empty; the summary of `g` says 50 empty, 2 distinct, and `a` (300) before `b` (150) as most common

### S2 · The Assistant's tool carries it

- Given: the same calculation
- When: the tool `titration_run_calculation` is called
- Then: its result has 50 rows and the same summary, with the highest `i` 499

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-result-summary` | M | none | titration works the summary out when a result is stored and answers it with the result |
| `02-summary-in-tool` | S | `01` | `titration_run_calculation` answers the summary |
