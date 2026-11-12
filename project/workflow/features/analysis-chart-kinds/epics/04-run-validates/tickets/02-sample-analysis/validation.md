# Validation 02 · Sample analysis with one chart per shape

Feature: `analysis-chart-kinds` · Epic: `04-run-validates` · Ticket: `02-sample-analysis`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100, Storybook http://localhost:6106.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5262/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` prints 200.

## Preconditions

- None (the stack seeds the samples).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s http://localhost:5262/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` | JSON list containing an analysis named `Chart kinds sample`; note its `id` as A |
| 2 | `curl -s http://localhost:5262/analyses/A -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` | Blocks include chart blocks titled `Stays by week`, `Stay length against age`, `Stay length distribution`, `Stay length by unit`, `Admissions by weekday and hour`, `Discharge steps`, `Weekly pending rate against limits`; a block titled `Stay length bins` (note its `id` as B); the code of each chart block contains its kind: `\"kind\":\"area\"`, `\"kind\":\"scatter\"`, `\"kind\":\"histogram\"`, `\"kind\":\"box-plot\"`, `\"kind\":\"heatmap\"`, `\"kind\":\"funnel\"`, `\"kind\":\"control\"` (spacing may differ) |
| 3 | `curl -s -X POST http://localhost:5262/analyses/A/runs -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -H "Idempotency-Key: <unique>" -d '{}'` and note the run id R; then `curl -s http://localhost:5262/analyses/A/runs/R -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` every 2 s until `status` is neither `queued` nor `running` (at most 180 s) | The run ended; no entry of `blocks` has `status` `failed`; `outputs` has 7 or more entries |
| 4 | From the finished run, read the output of block `Stay length bins` and note the dataset name the chart `Stay length distribution` uses in `data.datasetId` (read it in step 2's code) as `<dataset>` | A non-empty name |
| 5 | `curl -s -X POST http://localhost:5262/analyses/A/blocks/try -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -H "Idempotency-Key: <unique>" -d '{"type":"chart","afterBlockId":"B","code":"{\"schemaVersion\":1,\"kind\":\"histogram\",\"id\":\"swapped\",\"title\":\"Swapped\",\"data\":{\"datasetId\":\"<dataset>\"},\"bin\":{\"startField\":\"end\",\"endField\":\"start\"},\"series\":[{\"key\":\"stays\",\"field\":\"stays\",\"label\":\"Stays\",\"token\":\"chart-1\"}]}"}'` | `status` is `failed`; `reason` starts with `Chart data cannot be drawn:` |
| 6 | `curl -s -X POST http://localhost:5262/analyses/A/blocks/try -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -H "Idempotency-Key: <unique>" -d '{"type":"chart","afterBlockId":"B","code":"{\"schemaVersion\":1,\"kind\":\"pie\",\"id\":\"p\",\"title\":\"P\",\"data\":{\"datasetId\":\"<dataset>\"},\"x\":{\"field\":\"start\"},\"series\":[{\"key\":\"stays\",\"field\":\"stays\",\"label\":\"Stays\",\"token\":\"chart-1\"}]}"}'` | `status` is `failed`; `reason` starts with `Chart spec is not valid` |
| 7 | In a shell in `/home/andres/Helios/titration/.claude/worktrees/analysis-chart-kinds`: `pnpm --filter @titration/titration test > /tmp/tit.txt 2>&1; echo exit=$?` | `exit=0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
rm -f /tmp/tit.txt
```
