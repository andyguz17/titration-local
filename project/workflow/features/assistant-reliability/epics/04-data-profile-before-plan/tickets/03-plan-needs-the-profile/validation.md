# Validation 03 · The Plan needs the profile

Feature: `assistant-reliability` · Epic: `04-data-profile-before-plan` · Ticket: `03-plan-needs-the-profile`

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

- None (no analysis is created; the Plan is not approved).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant test 2>&1 \| grep -c -i "data profile"` | At least 1 |
| 2 | `grep -c "titration_get_data_profile" services/assistant/.agent/agents/assistant.md services/assistant/.agent/skills/product/tool-choice/SKILL.md services/assistant/.agent/skills/pages/page-home/SKILL.md services/assistant/.agent/skills/pages/page-analyses/SKILL.md` | Each file at least 1 |
| 3 | `grep -c -i "0 percent\|0%" services/assistant/.agent/agents/assistant.md` | At least 1 |
| 4 | `curl -N -s -X POST http://localhost:3000/conversations/val-profile-1/turns -H "Content-Type: application/json" -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "X-User-Role: editor" -d '{"text":"I want to look at labs that come back after the patient already went home: how often, by unit and week, which labs, and how long they take","context":{"page":{"path":"/analyses/new","label":"New analysis","kind":"analyses"},"analysisDefaults":{"periodStart":"2026-07-01","periodEnd":"2026-09-30","serviceLine":"All"}}}'` and wait for `paused` (up to 3 min) | A `tool.started` event with name `titration_get_data_profile` appears before the `confirm` event |
| 5 | `curl -s http://localhost:3000/conversations/val-profile-1 -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` and read `waitingFor.steps` | At most 8 steps; the last is titled `Save version 0.1 and run the analysis` |
| 6 | `curl -s -H "X-Organization-Id: northgate-health" http://localhost:5162/analyses/views/profile` and list the columns with `filledPercent` 0 | No step title of step 5 names any of those columns, in any wording (a column named `service_line` at 0 means no step "by service line") |
| 7 | `pnpm --filter @titration/assistant test` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Stop `aspire run`. The Conversation waits on a confirmation and may stay.
