# Epic 04 · By playbook

Feature: `library-analyses-by-playbook` · Status: see `state.json`

## Goal

The saved analyses are seen under the playbook each one started from, groups fold, and By date gives one list.

## Why this is one testable unit

It is seen on the tab Analyses with two test playbooks and five saved analyses.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py library-analyses-by-playbook up
python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py manual new
```

`lib.py manual new` makes two playbooks and five saved analyses named with one prefix, which it prints; `lib.py manual clean` removes them.

Open: http://localhost:5774/library, with the printed prefix in the search. Ready when: three headings show.

## Scenarios

### S1 · Grouped

- Given: two analyses from Alpha, one from Beta, two with no playbook
- When: the person looks at the table
- Then: three headings with their counts, No playbook last

### S2 · Fold

- Given: the group Alpha
- When: the person presses the control at the left of its heading, twice
- Then: its rows go, the heading stays; then they come back

### S3 · By date

- Given: the same analyses
- When: the person presses By date
- Then: one list, newest update first, no headings, the same columns

### S4 · Search

- Given: the printed prefix and "alpha two" in the search
- When: the person reads the table
- Then: one group with one analysis, counted as 1

### S5 · Just saved

- Given: `lib.py manual save "just saved"`
- When: the person opens Library again
- Then: it is first in the group Alpha and the count of Analyses went up by one

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-groups-in-the-service` | M | `03-a-column-per-fact/01-report-count` | Order by playbook, the groups and their counts |
| `02-group-heading-row` | M | none | The heading row that folds, in `@helios/ui` |
| `03-grouped-view` | M | `04-by-playbook/01-groups-in-the-service`, `04-by-playbook/02-group-heading-row`, `03-a-column-per-fact/02-one-line-table`, `02-two-tabs/03-states-per-tab` | By playbook, By date, folding, search, reading on |
