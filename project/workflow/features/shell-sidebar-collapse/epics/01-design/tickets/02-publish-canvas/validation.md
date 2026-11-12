# Validation 02 · Publish Shell canvas v17 and delete the proposal canvas

Feature: `shell-sidebar-collapse` · Epic: `01-design` · Ticket: `02-publish-canvas`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The canvas itself is checked by the orchestrator from the publish result; these steps check that the repo agrees with what was published.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/shell-sidebar-collapse.
```

Ready when: the folder exists.

## Preconditions

- The orchestrator's report for this ticket states the version id returned by the publish to `https://claude.ai/artifact/EdkVcxc2YNkMpsRNzzQBdQ` and that `https://claude.ai/artifact/KsUj71K1yKJbrz1YhVbCJ8` was deleted. Without both statements, FAIL at step 1.

## Steps

`M` stands for `docs/design/mockups/shell`; type the path in its place.

| # | Do | Expect |
|---|---|---|
| 1 | Read the orchestrator's report for this ticket | It names a version id for the Shell canvas, lists `Shell-Rail.dc.html` and `Shell-Dark.dc.html` among the published files, and says the proposal canvas was deleted |
| 2 | `grep -rn 'KsUj71K1yKJbrz1YhVbCJ8' --include='*.md' --include='*.json' --include='*.py' docs AGENTS.md ROADMAP.md \| wc -l` | `0` |
| 3 | `R=$(mktemp -d) && mkdir -p "$R/project" && cp M/canvas.json "$R/project/" && python3 -I M/build_shell.py "$R" >/dev/null && for f in "$R"/project/*.dc.html; do cmp -s "$f" "M/$(basename "$f")" \|\| echo "DIFF $(basename "$f")"; done` | Prints nothing |
| 4 | `git status --short docs/design/mockups/shell \| wc -l` | `0` (what was published is what is committed) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
