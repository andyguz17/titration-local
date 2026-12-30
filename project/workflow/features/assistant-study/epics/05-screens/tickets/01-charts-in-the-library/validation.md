# Validation 01 · The four charts of Study in the component library

Feature: `assistant-study` · Epic: `05-screens` · Ticket: `01-charts-in-the-library`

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
| 1 | `pnpm --filter @helios/ui check` | Exit code 0 |
| 2 | `pnpm --filter @helios/ui test` | Exit code 0, no failed test |
| 3 | `pnpm --filter @helios/ui build` | Exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
