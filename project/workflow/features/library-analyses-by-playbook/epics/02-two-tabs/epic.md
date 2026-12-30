# Epic 02 · Two tabs

Feature: `library-analyses-by-playbook` · Status: see `state.json`

## Goal

The Library opens in two folder tabs, Analyses and Reports, each with its count. What is saved is still found, opened and searched, each kind in its own place.

## Why this is one testable unit

Everything is seen on one page, http://localhost:5774/library.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py library-analyses-by-playbook up
python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py manual new
```

`lib.py manual new` makes two playbooks and five saved analyses named with one prefix, which it prints; `lib.py manual clean` removes them.

Open: http://localhost:5774/library. Ready when: the two tabs show their counts.

## Scenarios

### S1 · Two tabs

- Given: saved analyses and reports
- When: the person opens Library
- Then: they see Analyses, selected, and Reports, each with its count; there is no All

### S2 · Reports in their own tab

- Given: three reports made by the test data
- When: the person picks Reports and then a report
- Then: only reports are listed; the report opens

### S3 · Search across tabs

- Given: the printed prefix in the search field
- When: the person changes tab
- Then: the search stays; the counts say 5 and 3

### S4 · Nothing found

- Given: a search that matches nothing
- When: the person presses Clear search
- Then: the sentence of the tab shows first, then the list comes back

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-tab-with-count` | S | none | A count in the folder tab of `@helios/ui` |
| `02-page-in-two-tabs` | M | `02-two-tabs/01-tab-with-count` | The page, its tabs, the shared search |
| `03-states-per-tab` | S | `02-two-tabs/02-page-in-two-tabs` | Empty, no match, loading, error in each tab |
