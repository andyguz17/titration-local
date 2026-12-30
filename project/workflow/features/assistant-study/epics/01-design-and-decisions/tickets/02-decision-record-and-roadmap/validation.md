# Validation 02 · The decision record and the roadmap row

Feature: `assistant-study` · Epic: `01-design-and-decisions` · Ticket: `02-decision-record-and-roadmap`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/assistant-study.
```

Ready when: the worktree exists

## Preconditions

- none

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ls docs/decisions | grep -c "^0052-"` | 1 |
| 2 | `grep -c "0052" docs/decisions/README.md` | 1 or more |
| 3 | `grep -c "0052" docs/decisions/0018-assistant-contract.md` | 1 or more |
| 4 | `grep -c "assistant-study" ROADMAP.md` | 2 or more |
| 5 | `grep -ciE "langfuse|langsmith|phoenix" docs/decisions/0052-a-record-with-content-to-study-the-assistant.md` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
