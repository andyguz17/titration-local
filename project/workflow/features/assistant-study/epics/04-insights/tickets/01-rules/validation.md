# Validation 01 · The six rules

Feature: `assistant-study` · Epic: `04-insights` · Ticket: `01-rules`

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
| 1 | `pnpm --filter @titration/assistant test -- study` | Exit code 0, no failed test |
| 2 | `pnpm --filter @titration/assistant check` | Exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
