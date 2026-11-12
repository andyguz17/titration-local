# Validation 02 · The design records "Add block" alone at the foot of the list

Feature: `health-version-and-fixes` · Epic: `02-add-block` · Ticket: `02-analysis-brief-and-artboard`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/health-version-and-fixes.
```

Ready when: the folder exists.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `python3 -c "import re,sys; h=open('docs/design/mockups/analysis/Workbook-Editor.dc.html',encoding='utf-8').read(); feet=re.findall(r'<div class=\"an-edadd\">(.*?)</div>', h, re.S); print(len(feet), sum('Add block' in f for f in feet), sum('Ask to add' in f for f in feet))"` | Three numbers: the first ≥ 1, the second equal to the first, the third `0` |
| 2 | `grep -c 'Ask to add' docs/design/mockups/analysis/Workbook-Editor.dc.html` | A number ≥ 1 (the block head still draws it) |
| 3 | `grep -n '2026-11-09 | v8' docs/design/modules/02-analysis/brief.md` | One line, containing `#42` and `Add block` |
| 4 | `sed -n 19p docs/design/modules/02-analysis/brief.md` (point 4, Editor) | Mentions that the list ends with "Add block"; does not say "Add block and Ask to add" |
| 5 | `R=$(mktemp -d) && python3 -I docs/design/mockups/analysis/build_analysis.py "$R" >/dev/null && for f in "$R"/project/*.dc.html; do cmp -s "$f" "docs/design/mockups/analysis/$(basename "$f")" \|\| echo "DIFF $(basename "$f")"; done` | Prints nothing (regenerating into a scratch root yields the same artboards as the repo copies) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
