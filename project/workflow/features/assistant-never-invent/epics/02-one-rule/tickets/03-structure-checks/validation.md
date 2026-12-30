# Validation 03 · Structure checks

Feature: `assistant-never-invent` · Epic: `02-one-rule` · Ticket: `03-structure-checks`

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
| 1 | `pnpm --filter @titration/assistant test -- agent-knowledge-files prompt-flag-files system-prompt turn-system-prompt` | Exit 0 |
| 2 | `pnpm --filter @titration/assistant check` | Exit 0 |
| 3 | `grep -n "where_i_looked" services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts` | At least one line |
| 4 | `git diff --name-only origin/main -- .github` | No output (no new CI job) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Nothing.
