# Validation 02 · Templates, published analyses, runs and what a run offers

Feature: `report-workbook` · Epic: `01-reports-service` · Ticket: `02-read-lists`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/health` prints `200`.

## Preconditions

- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `T` means `http://localhost:5562`; `A` means `tests-pending-at-discharge`, a published analysis of the stack. Type them literally in every command.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s H T/reports/templates \| python3 -c "import json,sys; t=json.load(sys.stdin)['templates']; r=[x for x in t if x['availability']=='ready']; print(len(t), [x['id'] for x in r], len(r[0]['sections']), all(s['title'] and s['intent'] for s in r[0]['sections']))"` | `4 ['executive-briefing'] 4 True` |
| 2 | `curl -s H T/reports/sources/analyses \| python3 -c "import json,sys; a=json.load(sys.stdin)['analyses']; print(any(x['id']=='tests-pending-at-discharge' for x in a), all(x.get('name') and x.get('version') for x in a))"` | `True True` |
| 3 | `ID=$(curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{"name":"RW draft","periodStart":"2026-07-01","periodEnd":"2026-09-30"}' T/analyses \| python3 -c "import json,sys;print(json.load(sys.stdin)['id'])"); curl -s H T/reports/sources/analyses \| grep -c "$ID"; curl -s -o /dev/null -X DELETE H T/analyses/$ID` | `0` |
| 4 | `curl -s -o /dev/null -w "%{http_code}" H T/reports/sources/analyses/unknown/runs`; then the same without `-o /dev/null -w ...` | `404`; the body has `"code":"analysis_not_found"` |
| 5 | Make sure a run finished: read `curl -s H T/reports/sources/analyses/A/runs`; if `runs` is empty, `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{}' T/analyses/A/runs` once (409 `run_in_progress` is fine) and read the list every 15 seconds for up to 10 minutes | `runs` has 1 or more entries; the first has non-empty `id`, `ranAt`, `dataAsOf`, `trigger`, `version`. RUN is its `id` |
| 6 | `curl -s H T/reports/sources/analyses/A/runs/RUN/outputs \| python3 -c "import json,sys; d=json.load(sys.stdin); n=d['numbers']; print(sorted(d.keys()), len(n)>0, all('.' in x['ref'] and x['title'] and x['value'] not in (None,'') and x['output'] for x in n), len(d['tables'])>0)"` | `['figures', 'numbers', 'tables'] True True True` |
| 7 | `curl -s -w "\n%{http_code}" H T/reports/sources/analyses/A/runs/nope/outputs` | `"code":"run_not_found"` and `404` |
| 8 | `curl -s -o /dev/null -w "%{http_code}" -H "X-Organization-Id: other-org" T/reports/sources/analyses` | `400` or `404`, or `200` with an empty `analyses` list; never the Northgate analyses |
| 9 | `grep -c '"/reports/templates"\|"/reports/sources/analyses"\|"/reports/sources/analyses/{analysisId}/runs"\|"/reports/sources/analyses/{analysisId}/runs/{runId}/outputs"' services/titration/openapi/titration.json` (in the worktree) | `4` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Reports cannot be deleted in this feature; the ones you created stay.

```sh
nothing
```
