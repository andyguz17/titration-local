# Validation 01 · Name cell with kind icon

Feature: `library-page` · Epic: `03-library-page` · Ticket: `01-name-cell`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/library-page.
```

Ready when: `pnpm --version` prints a version (run `source /home/andres/Helios/titration/.claude/toolchain/env.sh` first if the orchestrator's prompt carries no env prefix).

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui check` | Exit 0 |
| 2 | `pnpm --filter @helios/ui test` | Exit 0, no failed test |
| 3 | `pnpm --filter @helios/ui build` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
