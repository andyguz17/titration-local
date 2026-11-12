# Validation 02 · Assistant prompt rewritten

Feature: `assistant-reliability` · Epic: `05-skills-as-guidance` · Ticket: `02-assistant-prompt-rewritten`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/assistant-reliability`. Needs Docker, the .NET 10 SDK, the Northgate data in HFS and `ANTHROPIC_API_KEY` in the environment the stack inherits.

```sh
pnpm --filter @titration/assistant check
pnpm --filter @titration/assistant test
cd apphost && aspire run -- --Assistant:Enabled=true
```

Ready when: `GET http://localhost:3000/health`, `GET http://localhost:5162/health` and `GET http://localhost:5160/health` answer 200.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -n -i "^## The cycle\|^## .*cycle" services/assistant/.agent/agents/assistant.md` | One heading |
| 2 | `grep -n -i "explore\|^- \*\*plan\|build\|verify\|report" services/assistant/.agent/agents/assistant.md \| head -20` | The five words appear, explore first and report last, after the cycle heading |
| 3 | `grep -c -i "discharge\|TPAD\|pending test\|v_pending\|encounters\|lab_orders\|test_catalog" services/assistant/.agent/agents/assistant.md` | `0` |
| 4 | `grep -c -i "confirm_plan\|three runs\|ask_person\|Save version 0.1 and run the analysis\|titration_update_analysis" services/assistant/.agent/agents/assistant.md` | At least 5 |
| 5 | `wc -l < services/assistant/.agent/agents/assistant.md` | Below 150 |
| 6 | `curl -N -s -X POST http://localhost:3000/conversations/val-cycle-1/turns -H "Content-Type: application/json" -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "X-User-Role: editor" -d '{"text":"I want to look at labs that come back after the patient already went home: how often, by unit and week, which labs, and how long they take","context":{"page":{"path":"/analyses/new","label":"New analysis","kind":"analyses"},"analysisDefaults":{"periodStart":"2026-07-01","periodEnd":"2026-09-30","serviceLine":"All"}}}'` and wait for `paused` (up to 3 min) | The stream has no `skill` event naming an analysis type; a `tool.started` for `titration_get_data_profile` precedes `confirm`; the `confirm` event has `steps` whose last title is `Save version 0.1 and run the analysis` |
| 7 | `pnpm --filter @titration/assistant test` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Stop `aspire run`. The Conversation waits on a confirmation and may stay.
