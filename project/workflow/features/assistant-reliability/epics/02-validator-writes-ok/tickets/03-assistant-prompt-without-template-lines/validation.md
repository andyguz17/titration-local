# Validation 03 · Assistant prompt without template lines

Feature: `assistant-reliability` · Epic: `02-validator-writes-ok` · Ticket: `03-assistant-prompt-without-template-lines`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/assistant-reliability`.

```sh
pnpm --filter @titration/assistant check
```

Ready when: the command exits 0.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c "Wrote and ran block" services/assistant/.agent/agents/assistant.md` | `0` |
| 2 | `grep -c -i "chart drawn" services/assistant/.agent/agents/assistant.md` | `0` |
| 3 | `grep -c -i "writes the line\|line of a done step\|line comes from the run" services/assistant/.agent/agents/assistant.md` | At least 1 |
| 4 | `grep -c -i "waits for data" services/assistant/.agent/agents/assistant.md` | `0` |
| 5 | `grep -c -i "no data to analyse yet\|has no views" services/assistant/.agent/agents/assistant.md` | At least 1 |
| 6 | `grep -c -i "ok run" services/assistant/.agent/skills/product/tool-choice/SKILL.md` | At least 1 |
| 7 | `wc -l < services/assistant/.agent/agents/assistant.md` | Below 150 |
| 8 | `pnpm --filter @titration/assistant test` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

None.
