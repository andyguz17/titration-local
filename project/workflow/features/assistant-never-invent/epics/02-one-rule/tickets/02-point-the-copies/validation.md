# Validation 02 · Point the copies

Feature: `assistant-never-invent` · Epic: `02-one-rule` · Ticket: `02-point-the-copies`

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
| 1 | `grep -rniE "do not invent rows\|never invent a button\|never state or estimate" services/assistant/.agent` | No output |
| 2 | `grep -rniE "never estimate\|will not estimate" services/assistant/.agent` | No output |
| 3 | `wc -l services/assistant/.agent/agents/*.md services/assistant/.agent/skills/*/*/SKILL.md` | Every file below 150 |
| 4 | `grep -c "flag:" services/assistant/.agent/skills/product/analysis-page/SKILL.md` | 2 (as before) |
| 5 | `pnpm --filter @titration/assistant test -- agent-knowledge-files prompt-flag-files` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Nothing.
