# Epic 03 · A column per fact

Feature: `library-analyses-by-playbook` · Status: see `state.json`

## Goal

Every fact about a saved analysis has its own column on one line, and the person sees how many reports were made from it and goes to them.

## Why this is one testable unit

It is seen on the tab Analyses with the test data, and compared with the line "Used in N reports" of the opened analysis.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py library-analyses-by-playbook up
python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py manual new
```

`lib.py manual new` makes two playbooks and five saved analyses named with one prefix, which it prints; `lib.py manual clean` removes them.

Open: http://localhost:5774/library, with the printed prefix in the search. Ready when: five analyses are listed.

## Scenarios

### S1 · A row

- Given: "alpha two", on version 2 with one report
- When: the person reads its row
- Then: name, Version 2, 1 report, data date, owner and update, each in its column, on one line

### S2 · No reports

- Given: "alpha one"
- When: the person reads its Reports column
- Then: None, muted, not a link

### S3 · To the reports

- Given: "beta one"
- When: the person picks 2 reports
- Then: the tab Reports opens with every report in view

### S4 · Open

- Given: "alpha two"
- When: the person picks its name
- Then: it opens on version 2, and "Used in 1 report" agrees with the Library

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-report-count` | M | none | `reportCount` in the Library list, and for the Assistant |
| `02-one-line-table` | M | `03-a-column-per-fact/01-report-count`, `02-two-tabs/02-page-in-two-tabs` | The six columns and the link of the count |
