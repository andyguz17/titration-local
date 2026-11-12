# Validation 01 · Analysis-type skills removed

Feature: `assistant-reliability` · Epic: `05-skills-as-guidance` · Ticket: `01-analysis-type-skills-removed`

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
| 1 | `test -e services/assistant/.agent/skills/analysis-types && echo present \|\| echo absent` | `absent` |
| 2 | `grep -r -c "analysis-type" services/assistant/.agent \| grep -v ":0" \| wc -l` | `0` |
| 3 | `grep -n "^kind:" services/assistant/.agent/skills/TEMPLATE.md` | One line listing `page`, `block` and `product` and nothing else |
| 4 | `grep -c "analysis-types" services/assistant/.agent/README.md services/assistant/README.md` | Both `0` |
| 5 | `grep -c "Analysis-type skills" services/assistant/.agent/agents/assistant.md` | `0` |
| 6 | `grep "^| 148 " docs/design/05-pending.md \| grep -c "superseded by 161"` | `1` |
| 7 | `grep -c "2026-11-03" docs/decisions/0020-assistant-skills-agents-and-client-tools.md` | At least 1 |
| 8 | `pnpm --filter @titration/assistant test` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

None.
