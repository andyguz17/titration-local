# Validation 02 · Publish Analysis canvas v28 and delete the proposal canvas

Feature: `analysis-delete` · Epic: `01-design` · Ticket: `02-publish-canvas`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The canvas itself is checked by the orchestrator from the publish result; these steps check that the repo agrees with what was published.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/analysis-delete.
```

Ready when: the folder exists.

## Preconditions

- The orchestrator's report for this ticket states the version id returned by the publish to `https://claude.ai/artifact/HPqdZsw4memrem9SJnHWx6` and that `https://claude.ai/artifact/Ep7A5T5EeDURxxfFyJ5Wno` was deleted. Without both statements, FAIL at step 1.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Read the orchestrator's report for this ticket | It names a version id for the Analysis canvas, lists `Library-Delete-Box.dc.html` among the published files, and says the proposal canvas was deleted |
| 2 | `grep -rn 'Ep7A5T5EeDURxxfFyJ5Wno' --include='*.md' --include='*.json' --include='*.py' docs AGENTS.md ROADMAP.md \| wc -l` | `0` |
| 3 | `R=$(mktemp -d) && python3 -I docs/design/mockups/analysis/build_analysis.py "$R" >/dev/null && for f in "$R"/project/*.dc.html; do cmp -s "$f" "docs/design/mockups/analysis/$(basename "$f")" \|\| echo "DIFF $(basename "$f")"; done` | Prints nothing |
| 4 | `git status --short docs/design/mockups/analysis \| wc -l` | `0` (what was published is what is committed) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
