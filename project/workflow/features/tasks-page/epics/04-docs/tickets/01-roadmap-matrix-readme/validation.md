# Validation 01 · ROADMAP, the manual testing matrix and the READMEs

Feature: `tasks-page` · Epic: `04-docs` · Ticket: `01-roadmap-matrix-readme`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. It never starts, stops or kills a server, a container or a process.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/tasks-page.
```

Ready when: the files exist.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c "tasks-assistant/brief.md\|tasks-in-report" ROADMAP.md docs/testing/MANUAL_TESTING_MATRIX.md` | Both files print `0` |
| 2 | `grep -c "Where it comes from" ROADMAP.md` | A number of 1 or more |
| 3 | `sed -n '7p' ROADMAP.md \| grep -c "Tasks page"` | `1` |
| 4 | `grep -c "Where it comes from\|Open at this passage" docs/testing/MANUAL_TESTING_MATRIX.md` | A number of 2 or more |
| 5 | `awk '/T9/,0' docs/testing/MANUAL_TESTING_MATRIX.md \| grep -n "^| 9\." \| grep -c "Team\|Mine"` | `0` |
| 6 | `grep -rc "Do it with the assistant" ROADMAP.md docs/testing/MANUAL_TESTING_MATRIX.md apps/web/README.md` | Every file prints `0` |
| 7 | `git status --short \| grep -v "^ M\|^M \|^A \|^??" \| wc -l` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
