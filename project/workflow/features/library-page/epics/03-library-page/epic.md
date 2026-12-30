# Epic 03 · The Library page

Feature: `library-page` · Status: see `state.json`

## Goal

A person picks Library in the menu and sees what the Organization saved, filters it, searches it, and always sees the same page whether it is empty, loading, failed or has no match.

## Why this is one testable unit

Everything is seen on one page of the web, `/library`, with analyses saved through the product.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py library-page up
```

Open: `http://localhost:5874/library`. Ready when: the heading "Library" shows.

## Scenarios

### S1 · Empty

- Given: a fresh stack, nothing saved
- When: the person picks Library in the menu
- Then: "Library", the sentence "Everything you and your team have saved: analyses and reports.", New conversation; All 0, Analyses 0, Reports disabled; "Nothing saved yet" and "An analysis is listed here once you save it to the Library from its conversation."

### S2 · The list

- Given: the person asked the Assistant for an analysis in a conversation and pressed Save to Library
- When: they pick Library
- Then: the analysis is the first row: its icon, its name, a second line "Analysis · made by the Assistant, no playbook · version N" (or "from the playbook <name>"), Data "As of <date time>", Owner "Maya Okafor", Updated "Today HH:MM"; columns are Name, Data, Owner, Updated; All 1 and Analyses 1; there is no Status column and no order control

### S3 · Search and no result

- Given: the list of S2
- When: they type part of the name, then `zzzz`
- Then: first the row stays and the counts follow; then "Nothing in the Library matches this search", "Nothing saved has “zzzz” in its name, its playbook or its owner." and Clear search, which brings the list back

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-name-cell` | S | none | Name cell with kind icon and second line in `@helios/ui` |
| `02-page-and-table` | M | `02-library-list/01-list-library`, `03-library-page/01-name-cell` | Menu entry, route, head, filters with counts, table |
| `03-search-and-states` | M | `02-library-list/02-search-and-paging`, `03-library-page/02-page-and-table` | Search, more rows on scrolling, the four states |
