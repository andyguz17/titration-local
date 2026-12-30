# Validation 01 · Write the rule

Feature: `assistant-never-invent` · Epic: `02-one-rule` · Ticket: `01-write-the-rule`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. It never judges how the Assistant answers.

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
| 1 | `wc -l services/assistant/.agent/agents/assistant.md` | A number below 150 |
| 2 | `grep -c "where_i_looked" services/assistant/.agent/agents/assistant.md` | 2 or more (the tool list and the rule) |
| 3 | `grep -niE "never estimate\|will not estimate\|do not estimate" services/assistant/.agent/agents/assistant.md` | No output |
| 4 | `grep -niE "approximation\|not verified" services/assistant/.agent/agents/assistant.md` | At least one line for each word |
| 5 | `pnpm --filter @titration/assistant test -- agent-knowledge-files prompt-flag-files system-prompt` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Nothing.
