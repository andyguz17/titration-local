# Validation 01 · TPAD analysis-type skill

Feature: `analysis-one-shot` · Epic: `04-one-shot-describe` · Ticket: `01-tpad-analysis-type-skill`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/analysis-one-shot`. Needs Docker, the .NET 10 SDK, the Northgate data in HFS and `ANTHROPIC_API_KEY` in the environment the stack inherits.

```sh
pnpm --filter @titration/assistant check
pnpm --filter @titration/assistant test
cd apphost && aspire run -- --Assistant:Enabled=true
```

Ready when: `GET http://localhost:3000/health` answers 200 and `GET http://localhost:5162/health` answers 200.

## Preconditions

- None (no analysis is created in these steps; the Plan is not approved).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ls services/assistant/.agent/skills/analysis-types/` | `README.md` and `tests-pending-at-discharge` |
| 2 | `grep -n "^## " services/assistant/.agent/skills/analysis-types/tests-pending-at-discharge/SKILL.md` | `## Use when`, `## Know`, `## Usually matters`, `## Avoid`, `## Check`, `## Pitfalls` in this order; no `## Do` |
| 3 | `wc -l < services/assistant/.agent/skills/analysis-types/tests-pending-at-discharge/SKILL.md` | Below 150 |
| 4 | `grep -c -i "Dr\.\|Fletcher\|et al" services/assistant/.agent/skills/analysis-types/tests-pending-at-discharge/SKILL.md` | 0 |
| 5 | `grep -c "tests-pending-at-discharge" services/assistant/.agent/README.md` | At least 1 |
| 6 | `curl -N -s -X POST http://localhost:3000/conversations/val-tpad-1/turns -H "Content-Type: application/json" -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "X-User-Role: editor" -d '{"text":"I want to look at labs that come back after the patient already went home: how often, by unit and week, which labs, and how long they take","context":{"page":{"path":"/analyses/new","label":"New analysis","kind":"analyses"},"analysisDefaults":{"periodStart":"2026-07-01","periodEnd":"2026-09-30","serviceLine":"All"}}}'` and wait for `paused` | The stream has a `skill` event (or a `tool.started` for the skills loader) naming `tests-pending-at-discharge` before the `confirm` event |
| 7 | `curl -s http://localhost:3000/conversations/val-tpad-1 -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` and read `waitingFor.steps` | At most 8 steps; their titles, read together, mention a rate or share of discharges, which tests are most often pending, and time to result (or never resulted), in any wording |
| 8 | Same as step 6 on `val-tpad-2` with the text "Show me how many lab results each ordering provider produced per month, and the busiest weekday" | No `skill` event names `tests-pending-at-discharge`; in `GET /conversations/val-tpad-2` no step title contains "discharge" or "pending" |
| 9 | `pnpm --filter @titration/assistant test` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Stop `aspire run`. The two Conversations wait on a confirmation and may stay.
