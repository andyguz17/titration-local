# Validation 02 · Places list component

Feature: `assistant-never-invent` · Epic: `01-where-i-looked` · Ticket: `02-places-list-component`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/assistant-never-invent.
```

Ready when: `pnpm install --frozen-lockfile` has been run in that folder.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui test -- where-i-looked` | Exit 0; at least 3 tests pass |
| 2 | `pnpm --filter @helios/ui check` | Exit 0 |
| 3 | `pnpm --filter @helios/ui build-storybook` | Exit 0 |
| 4 | `grep -rn "WhereILooked" packages/ui/src/index.ts` | One export line |
| 5 | `grep -rln "Lab orders" packages/ui/src/components` | A stories file is listed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Nothing.
