# Validation 01 · Try endpoint

Feature: `assistant-reliability` · Epic: `03-try-block` · Ticket: `01-try-endpoint`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/assistant-reliability`. Needs Docker and the .NET 10 SDK.

```sh
pnpm --filter @titration/titration check
pnpm --filter @titration/titration test
cd apphost && aspire run
```

Ready when: `GET http://localhost:5162/health` answers 200 and `GET http://localhost:5170/health` answers 200.

## Preconditions

- Headers for every request: `-H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json"`; creating POSTs also send a fresh `-H "Idempotency-Key: <unique>"`.
- An analysis `A` with block `Q`, a query `-- output: dup` returning two rows with the same `k` `a`, and one finished run (steps 1, 2 and 4 of validation `01-chart-rules-in-run/02`, without the chart block). Note the count `R` of `GET /analyses/A/runs` items.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5162/analyses/A/blocks/try -d '{"type":"query","code":"select 1 as one"}'` | `200`; body has `"status":"ok"`, an output with `"columns":["one"]` and `"rows":1` |
| 2 | `curl -s http://localhost:5162/analyses/A/runs` and count `items` | Equal to `R` |
| 3 | `curl -s -X POST http://localhost:5162/analyses/A/blocks/try -d '{"type":"chart","code":"{\"schemaVersion\":1,\"kind\":\"bar\",\"id\":\"bars\",\"title\":\"Bars\",\"data\":{\"datasetId\":\"dup\"},\"x\":{\"field\":\"k\"},\"series\":[{\"key\":\"v\",\"field\":\"v\",\"label\":\"V\",\"token\":\"chart-1\"}]}"}'` | `"status":"failed"` and a `reason` starting `Chart data cannot be drawn` containing `repeats` |
| 4 | `curl -s -X POST http://localhost:5162/analyses/A/blocks/try -d '{"type":"query","code":"selec 1"}'` | `200` and `"status":"failed"` with a non-empty `reason` |
| 5 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5162/analyses/A/blocks/try -d '{"type":"commentary","code":"x"}'` | `400` and `invalid_body` |
| 6 | Create a second analysis `B` (step 1 of validation `01-chart-rules-in-run/02`) with no run, then try the chart of step 3 on `B` | `409` and `no_run_yet` |
| 7 | On `B` try `{"type":"query","code":"select 2 as two"}` | `200` and `"status":"ok"` |
| 8 | `curl -s http://localhost:5162/analyses/A/runs` and count `items` | Still `R` |
| 9 | `curl -s http://localhost:5162/openapi/v1.json \| grep -c "TryBlock"` | At least 1 |
| 10 | `grep -c "blocks/try" services/titration/README.md` | At least 1 |
| 11 | `pnpm --filter @titration/titration test` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Stop `aspire run`. The probe analyses may stay.
