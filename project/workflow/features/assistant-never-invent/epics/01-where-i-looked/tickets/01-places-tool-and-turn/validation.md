# Validation 01 · Places tool and turn

Feature: `assistant-never-invent` · Epic: `01-where-i-looked` · Ticket: `01-places-tool-and-turn`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. It never judges what the Assistant says.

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
| 1 | `pnpm --filter @titration/assistant test -- suggest-next where-i-looked turn-recorder strands-event-mapper` | Exit 0; the suite names a `where_i_looked` tool test and a recorder test |
| 2 | `pnpm --filter @titration/assistant check` | Exit 0 |
| 3 | `pnpm --filter @titration/web test -- assistant` and `pnpm --filter @titration/web check` | Exit 0 |
| 4 | `ls services/assistant/migrations \| tail -2` | The last file starts with `0028_` and the one before is `0027_prompt_model_tiers.sql` |
| 5 | `grep -c "where_i_looked" services/assistant/.agent/agents/assistant.md services/assistant/.agent/skills/product/tool-choice/SKILL.md` | Both files report 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Nothing.
