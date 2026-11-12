# Validation 01 · Shell generator, artboards and documents for the sidebar's foot control

Feature: `shell-sidebar-collapse` · Epic: `01-design` · Ticket: `01-brief-and-artboards`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/shell-sidebar-collapse.
```

Ready when: the folder exists.

## Preconditions

- None.

## Steps

`M` stands for `docs/design/mockups/shell` in every command; type the path in its place.

| # | Do | Expect |
|---|---|---|
| 1 | `ls M/*.dc.html \| wc -l` | `22` |
| 2 | `grep -c 'Shell-Rail.dc.html\|Shell-Dark.dc.html' M/canvas.json` | `2` or more |
| 3 | `grep -l 'Collapse menu' M/Main.dc.html M/Shell-Dark.dc.html \| wc -l` | `2` |
| 4 | `grep -l 'aria-label="Expand menu"' M/Shell-Dark-Rail.dc.html M/Shell-Rail.dc.html \| wc -l` | `2` |
| 5 | `grep -o 'role="tooltip"[^>]*>[^<]*' M/Shell-Dark-Rail.dc.html; grep -c '⌘B' M/Shell-Dark-Rail.dc.html` | A line containing `Expand menu`; then `1` or more |
| 6 | `grep -o 'role="tooltip"[^>]*>[^<]*' M/Shell-Rail.dc.html; grep -c '<html lang="en" data-theme="dark"' M/Shell-Rail.dc.html; grep -c '<html lang="en" data-theme="dark"' M/Shell-Dark.dc.html` | A line containing `Reports`; then `0`; then `1` |
| 7 | `grep -l 'nav-item__label">Mappings' M/*.dc.html \| wc -l; grep -l 'nav-item__label">Transforms' M/Main.dc.html \| wc -l; grep -l 'class="pp-\|\.pp-' M/*.dc.html \| wc -l` | `0`, `1`, `0` |
| 8 | `grep -c 'Collapse or expand the menu' M/Shortcuts.dc.html` | `1` or more |
| 9 | `python3 -I docs/design/mockups/check_dc.py M; echo exit=$?` | Every artboard line ends `OK`; `exit=0` |
| 10 | `R=$(mktemp -d) && mkdir -p "$R/project" && cp M/canvas.json "$R/project/" && python3 -I M/build_shell.py "$R" >/dev/null && for f in "$R"/project/*.dc.html; do cmp -s "$f" "M/$(basename "$f")" \|\| echo "DIFF $(basename "$f")"; done; cmp -s "$R/project/canvas.json" M/canvas.json \|\| echo "DIFF canvas.json"` | Prints nothing |
| 11 | `B=docs/design/modules/00-shell/brief.md; grep -c '2026-11-11 \| v19' $B; grep -c 'Operate (CDS Hooks, Data)' $B; grep -ci 'version 17' $B; grep -c 'Collapse menu' $B` | `1`, `0`, `1` or more, `1` or more |
| 12 | `grep -ci 'sidebar collapses' docs/design/01-design-system.md docs/design/mockups/artboard-contract.md` | Both files end `:0` |
| 13 | `grep 'Titration Shell and Navigation' docs/design/03-artifacts.md \| grep -c 'v17'; grep 'Titration Shell and Navigation' docs/design/03-artifacts.md \| grep -c '22 artboards'` | `1` and `1` |
| 14 | `git status --short \| grep -v ' docs/' \| wc -l` | `0` (only files under `docs/` changed) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
