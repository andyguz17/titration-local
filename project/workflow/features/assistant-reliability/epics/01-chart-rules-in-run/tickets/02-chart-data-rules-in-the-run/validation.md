# Validation 02 · Chart data rules in the run

Feature: `assistant-reliability` · Epic: `01-chart-rules-in-run` · Ticket: `02-chart-data-rules-in-the-run`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/assistant-reliability`. Needs Docker and the .NET 10 SDK.

```sh
pnpm --filter @titration/titration check
pnpm --filter @titration/titration test
cd apphost && aspire run
```

Ready when: `GET http://localhost:5162/health` answers 200 and `GET http://localhost:5170/health` (HFS) answers 200.

## Preconditions

- Headers for every request: `-H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json"`; every POST also sends a fresh `-H "Idempotency-Key: <unique>"`.
- Step 1 creates the analysis used by the rest; keep its `id` as `A`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -X POST http://localhost:5162/analyses -d '{"name":"Chart rules probe","periodStart":"2026-01-01","periodEnd":"2026-03-31","serviceLine":"All"}'` | 201 with an `id`; call it `A` |
| 2 | `curl -s -X POST http://localhost:5162/analyses/A/blocks -d '{"type":"query","title":"Dup","code":"-- output: dup\nselect '"'"'a'"'"' as k, 1 as v union all select '"'"'a'"'"' as k, 2 as v"}'` | 201 with a block `id`; call it `Q` |
| 3 | `curl -s -X POST http://localhost:5162/analyses/A/blocks -d '{"type":"chart","title":"Bars","afterBlockId":"Q","code":"{\"schemaVersion\":1,\"kind\":\"bar\",\"id\":\"bars\",\"title\":\"Bars\",\"data\":{\"datasetId\":\"dup\"},\"x\":{\"field\":\"k\"},\"series\":[{\"key\":\"v\",\"field\":\"v\",\"label\":\"V\",\"token\":\"chart-1\"}]}"}'` | 201 with a block `id`; call it `C` |
| 4 | `curl -s -X POST http://localhost:5162/analyses/A/runs -d '{}'` then poll `curl -s http://localhost:5162/analyses/A/runs/<runId>` every 2 s until `status` is not `queued` or `running` (at most 120 s) | The run's `status` is `failed` |
| 5 | In the same run body, read the block entries for `Q` and `C` | `Q` has status `ok`; `C` has status `failed` and a reason that starts with `Chart data cannot be drawn` and contains `Row id "a" repeats` |
| 6 | `curl -s -X POST http://localhost:5162/analyses/A/blocks/Q/runs -d '{"code":"-- output: dup\nselect '"'"'a'"'"' as k, 1 as v union all select '"'"'b'"'"' as k, 2 as v"}'` and poll until it ends | Status `ok` for `Q` |
| 7 | `curl -s -X POST http://localhost:5162/analyses/A/runs -d '{"blocks":[{"id":"Q","code":"-- output: dup\nselect '"'"'a'"'"' as k, 1 as v union all select '"'"'b'"'"' as k, 2 as v"}]}'` and poll until it ends | Run `status` `ok`; `C` status `ok` with an output of kind `chart` |
| 8 | `curl -s -X POST http://localhost:5162/analyses/A/blocks/C/runs -d '{"code":"{\"schemaVersion\":1,\"kind\":\"bar\",\"bogus\":true,\"id\":\"bars\",\"title\":\"Bars\",\"data\":{\"datasetId\":\"dup\"},\"x\":{\"field\":\"k\"},\"series\":[{\"key\":\"v\",\"field\":\"v\",\"label\":\"V\",\"token\":\"chart-1\"}]}"}'` and poll until it ends | `C` status `failed` and its reason starts with `Chart spec is not valid` |
| 9 | `pnpm --filter @titration/titration test 2>&1 \| grep -i -c "chart-data-cases\|ChartDataCases"` | At least 1 |
| 10 | `grep -c "chart-data-cases" services/titration/README.md` | At least 1 |
| 11 | `pnpm --filter @titration/titration test` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Stop `aspire run`. The probe analysis may stay.
