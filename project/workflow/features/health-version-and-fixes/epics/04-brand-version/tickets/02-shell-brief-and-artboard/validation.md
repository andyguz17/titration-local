# Validation 02 · The Shell design records the version under the brand

Feature: `health-version-and-fixes` · Epic: `04-brand-version` · Ticket: `02-shell-brief-and-artboard`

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
| 1 | `grep -n '2026-11-09 | v18' docs/design/modules/00-shell/brief.md` | One line containing `#126` |
| 2 | `sed -n 16p docs/design/modules/00-shell/brief.md \| grep -c 'moved from the brand to the user menu'` | `0` |
| 3 | `sed -n 25p docs/design/modules/00-shell/brief.md \| grep -c 'Titration v0.1.0 · Helios FHIR Server'` | `0` |
| 4 | `grep -n '^| 59 |' docs/design/05-pending.md \| grep -c 'version in the user menu'` | `0` |
| 5 | `python3 -c "h=open('docs/design/mockups/shell/Menus.dc.html',encoding='utf-8').read(); print('Helios FHIR Server' in h, 'v0.1.0 · Helios' in h)"` | `True False` |
| 6 | `python3 -c "import re; h=open('docs/design/mockups/shell/Main.dc.html',encoding='utf-8').read(); i=h.find('Titration'); print(bool(re.search(r'v0\.\d+\.\d+|>dev<', h[i:i+600])))"` | `True` |
| 7 | `R=$(mktemp -d) && mkdir -p "$R/project" && cp docs/design/mockups/shell/canvas.json "$R/project/" && python3 -I docs/design/mockups/shell/build_shell.py "$R" >/dev/null && for f in "$R"/project/*.dc.html; do cmp -s "$f" "docs/design/mockups/shell/$(basename "$f")" \|\| echo "DIFF $(basename "$f")"; done` | Prints nothing (regenerating into a scratch root yields the same artboards as the repo copies) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
