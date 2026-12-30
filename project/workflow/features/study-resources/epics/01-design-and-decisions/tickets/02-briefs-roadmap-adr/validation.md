# Validation 02 · The feature brief, its roadmap row and the amended decision

Feature: `study-resources` · Epic: `01-design-and-decisions` · Ticket: `02-briefs-roadmap-adr`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/study-resources.
```

Ready when: the folder exists and `git -C /home/andres/Helios/titration/.claude/worktrees/study-resources status` answers.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `test -f docs/modules/13-study/study-resources/brief.md && grep -c "#780\|issues/780" docs/modules/13-study/study-resources/brief.md` | 1 or more |
| 2 | `grep -c "study-resources" ROADMAP.md docs/modules/13-study/README.md` | both counts are 1 or more |
| 3 | `grep -il "flag" docs/decisions/0052-*.md` | the file is listed |
| 4 | `grep -c "by hand\|By hand" docs/modules/13-study/study-resources/brief.md` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
