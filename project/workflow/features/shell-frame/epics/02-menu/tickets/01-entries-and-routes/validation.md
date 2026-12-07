# Validation 01 · The entries of the new menu and the routes that stay

Feature: `shell-frame` · Epic: `02-menu` · Ticket: `01-entries-and-routes`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: GET http://localhost:5274 answers 200.

## Preconditions

- None. "Current entry" means the menu item (inside the element with `data-slot="sidebar"`) that carries `aria-current="page"` or `data-active="true"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5274/analyses | The main region shows the Analyses page (the word "Analyses" appears in it); no menu entry is current |
| 2 | Open http://localhost:5274/reports | The main region shows the Reports page (the word "Reports" appears in it); no menu entry is current |
| 3 | Open http://localhost:5274/cds-hooks, then /explore/view-definitions, /explore/sql-queries, /explore/sql-views | Each address stays in the address bar and its main region is not empty; no menu entry is current |
| 4 | Open http://localhost:5274/ | The Home page of the earlier design shows in the main region; no menu entry is current |
| 5 | Open http://localhost:5274/data/sources, then /data/transforms, then /data/monitoring | Each page opens with a non-empty main region; on all three the current entry is "Data" |
| 6 | Open http://localhost:5274/admin | The address becomes /admin/credentials; the current entry is "Admin" |
| 7 | Open http://localhost:5274/tasks | The Tasks page opens; the current entry is "Tasks" |
| 8 | Open http://localhost:5274/library, then /playbooks, then /search | None opens a page: the main region shows what http://localhost:5274/this-does-not-exist shows; no menu entry is current |
| 9 | Run `grep -c "Playbooks" /home/andres/Helios/titration/.claude/worktrees/shell-frame/docs/decisions/0013-web-app-architecture.md` and `grep -c "2026-11-20" ` on the same file | Both print a number greater than 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
