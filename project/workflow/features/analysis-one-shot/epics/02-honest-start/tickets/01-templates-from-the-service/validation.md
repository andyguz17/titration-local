# Validation 01 · Templates from the service

Feature: `analysis-one-shot` · Epic: `02-honest-start` · Ticket: `01-templates-from-the-service`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/analysis-one-shot`. Needs Docker and the .NET 10 SDK.

```sh
pnpm --filter @titration/titration test
cd apphost && aspire run
```

Ready when: `GET http://localhost:5162/health` answers 200.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -H "X-Organization-Id: northgate-health" http://localhost:5162/analyses/templates` | Status 200, body `{"items":[]}` |
| 2 | `curl -s -o /dev/null -w "%{http_code}" -H "X-Organization-Id: northgate-health" -H "Idempotency-Key: v-tpl-1" -H "Content-Type: application/json" -d '{"template":"tpad","title":"T","periodStart":"2026-01-01","periodEnd":"2026-03-31","serviceLine":"All"}' http://localhost:5162/analyses/from-template` | `404` |
| 3 | Same as step 2 but print the body | Body contains `"code":"template-not-found"` |
| 4 | Same as step 2 without the `Idempotency-Key` header | `400` and the body contains `idempotency-key-required` |
| 5 | `curl -s http://localhost:5162/openapi/v1.json \| grep -c "ListAnalysisTemplates\|CreateAnalysisFromTemplate"` | 2 or more |
| 6 | `pnpm --filter @titration/titration test` | Exit 0 |
| 7 | `cd services/mcp && dotnet test` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Stop `aspire run` (Ctrl+C in its terminal).
