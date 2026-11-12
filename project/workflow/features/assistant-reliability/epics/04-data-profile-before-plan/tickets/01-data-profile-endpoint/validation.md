# Validation 01 · Data profile endpoint

Feature: `assistant-reliability` · Epic: `04-data-profile-before-plan` · Ticket: `01-data-profile-endpoint`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/assistant-reliability`. Needs Docker, the .NET 10 SDK and the Northgate data in HFS (`pnpm --filter @titration/fhir-load load …` per its README when `GET /analyses/views` lists no view).

```sh
pnpm --filter @titration/titration check
pnpm --filter @titration/titration test
cd apphost && aspire run
```

Ready when: `GET http://localhost:5162/health` answers 200 and `curl -s -H "X-Organization-Id: northgate-health" http://localhost:5162/analyses/views` lists at least one view.

## Preconditions

- Header for every request: `-H "X-Organization-Id: northgate-health"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s http://localhost:5162/analyses/views \| node -e "let s='';process.stdin.on('data',d=>s+=d).on('end',()=>console.log(JSON.parse(s).items.length))"` | A number `N` of at least 1 |
| 2 | `curl -s -w "\n%{http_code}" http://localhost:5162/analyses/views/profile` | `200` |
| 3 | Same body, count `items` | Equal to `N` |
| 4 | In the body, for every item check `rows` and `columns` | Every `rows` is above 0 and every `columns` has at least one entry with `name`, `type`, `meaning`, `filledPercent` and `distinct` |
| 5 | In the body, find an item with `periodColumn` | It has `from` and `to`, and `from` is not after `to` |
| 6 | In the body, every `filledPercent` | Between 0 and 100 inclusive |
| 7 | `curl -s http://localhost:5162/openapi/v1.json \| grep -c "GetDataProfile"` | At least 1 |
| 8 | `grep -c "views/profile" services/titration/README.md` | At least 1 |
| 9 | `pnpm --filter @titration/titration test` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Stop `aspire run`.
