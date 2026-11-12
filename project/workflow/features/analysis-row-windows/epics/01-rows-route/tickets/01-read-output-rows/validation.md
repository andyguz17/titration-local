# Validation 01 · Read a window of an output's rows

Feature: `analysis-row-windows` · Epic: `01-rows-route` · Ticket: `01-read-output-rows`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/analysis-row-windows`.

## Preconditions

Run everything in one shell (or keep the values in `/tmp/arw-*.txt`).

- `H="-H X-Organization-Id:northgate-health -H X-User-Id:validator -H Content-Type:application/json"`, `A=http://localhost:5362/analyses/tests-pending-at-discharge`, `B=tests-pending-at-discharge-b2`.
- The samples are seeded: `curl -s -o /dev/null -w '%{http_code}' $H $A` prints `200`.
- A run whose block 2 produced 5,000 numbered rows, its id in `RUN`: `RUN=$(curl -s -X POST $H -H "Idempotency-Key: arw-$(date +%s%N)" -d '{"blockId":"'$B'","blocks":[{"id":"'$B'","code":"with recursive n(i) as (select 1 union all select i+1 from n where i < 5000) select i, i*2 as doubled from n"}]}' $A/runs | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])")`. If the service answers 400 to that body, send only `{"blocks":[...]}` (the run may end `failed` after block 2; these steps read block 2's output only).
- Poll `curl -s $H $A/runs/$RUN` every 5 seconds for up to 3 minutes until block `$B` has ended.
- The table's name in `OUT`: `OUT=$(curl -s $H $A/runs/$RUN | python3 -c "import json,sys; print([o['name'] for o in json.load(sys.stdin)['outputs'] if o['blockId']=='$B' and o['kind']=='table'][0])")`. `R=$A/runs/$RUN/outputs/$OUT`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s $H "$R/rows?offset=200&limit=200" \| python3 -c "import json,sys; d=json.load(sys.stdin); print(d['offset'], d['storedRows'], len(d['rows']), d['rows'][0][0], d['rows'][-1][0])"` | `200 5000 200 201 400` |
| 2 | `curl -s $H "$R/rows" \| python3 -c "import json,sys; d=json.load(sys.stdin); print(d['offset'], d['storedRows'], len(d['rows']), d['rows'][0][0])"` | `0 5000 500 1` |
| 3 | `curl -s $H "$R/rows?offset=4900&limit=500" \| python3 -c "import json,sys; d=json.load(sys.stdin); print(len(d['rows']), d['rows'][-1][0])"` | `100 5000` |
| 4 | `for o in 5000 999999; do curl -s -w ' %{http_code}\n' $H "$R/rows?offset=$o" \| python3 -c "import sys,json; t=sys.stdin.read().rsplit(' ',1); print(len(json.loads(t[0])['rows']), t[1].strip())"; done` | `0 200` twice |
| 5 | `for q in 'limit=0' 'limit=501' 'limit=abc' 'offset=-1' 'offset=abc'; do curl -s -w ' %{http_code}\n' $H "$R/rows?$q" \| python3 -c "import sys,json; t=sys.stdin.read().rsplit(' ',1); d=json.loads(t[0]); print(t[1].strip(), all(k in d for k in ('code','message','correlationId')))"; done` | `400 True` five times |
| 6 | `for p in "$A/runs/$RUN/outputs/no-such-output" "$A/runs/run_nope/outputs/$OUT" "http://localhost:5362/analyses/no-such-analysis/runs/$RUN/outputs/$OUT"; do a=$(curl -s -w ' %{http_code}' $H "$p/csv" \| python3 -c "import sys,json; t=sys.stdin.read().rsplit(' ',1); print(json.loads(t[0])['code'], t[1])"); b=$(curl -s -w ' %{http_code}' $H "$p/rows" \| python3 -c "import sys,json; t=sys.stdin.read().rsplit(' ',1); print(json.loads(t[0])['code'], t[1])"); [ "$a" = "$b" ] && echo same "$a" \|\| echo differ "$a" / "$b"; done` | Three lines, each starting `same` and ending `404` |
| 7 | `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: other-org' "$R/rows"` | `404`, or `400` (the development guard rejects any Organization but the configured one); never `200` |
| 8 | `curl -s http://localhost:5362/openapi/v1.json \| python3 -c "import sys; t=sys.stdin.read(); print('ReadOutputRows' in t, 'OutputRows' in t)"` | `True True` |
| 9 | `curl -s $H $A/runs/$RUN \| python3 -c "import json,sys; o=[o for o in json.load(sys.stdin)['outputs'] if o['name']=='$OUT'][0]; print(len(o['payload']['rows']))"` | `500` (validated after epic 03: the run carries only the first window; `storedRows` stays 5000) |
| 10 | In the worktree: `cd services/titration && env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs dotnet test --filter "FullyQualifiedName~ReadOutputRows\|FullyQualifiedName~RowWindow" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -5` | At least one `Passed!` line, no `Failed!`, no `No test matches` |
| 11 | `grep -c 'AnalysisRuns__RowWindowRows' services/titration/README.md` in the worktree | `1` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X POST $H -H "Idempotency-Key: arw-restore-$(date +%s%N)" -d '{}' $A/runs   # the seeded code runs again and becomes the latest result
```
