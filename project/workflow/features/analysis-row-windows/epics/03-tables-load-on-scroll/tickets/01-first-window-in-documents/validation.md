# Validation 01 · The analysis and the run carry the first window of each table

Feature: `analysis-row-windows` · Epic: `03-tables-load-on-scroll` · Ticket: `01-first-window-in-documents`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/analysis-row-windows`.

## Preconditions

Run everything in one shell.

- `H="-H X-Organization-Id:northgate-health -H X-User-Id:validator -H Content-Type:application/json"`, `A=http://localhost:5362/analyses/tests-pending-at-discharge`, `B=tests-pending-at-discharge-b2`.
- A run whose block 2 produced 5,000 numbered rows, its id in `RUN`: `RUN=$(curl -s -X POST $H -H "Idempotency-Key: arw-$(date +%s%N)" -d '{"blockId":"'$B'","blocks":[{"id":"'$B'","code":"with recursive n(i) as (select 1 union all select i+1 from n where i < 5000) select i, i*2 as doubled from n"}]}' $A/runs | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])")` (if the service answers 400 to that body, send only `{"blocks":[...]}`). Poll `curl -s $H $A/runs/$RUN` every 5 seconds for up to 3 minutes until block `$B` has ended.
- `OUT=$(curl -s $H $A/runs/$RUN | python3 -c "import json,sys; print([o['name'] for o in json.load(sys.stdin)['outputs'] if o['blockId']=='$B' and o['kind']=='table'][0])")`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s $H $A \| python3 -c "import json,sys; d=json.load(sys.stdin); t=[o['table'] for b in d['blocks'] if b['id']=='$B' for o in b['result']['outputs'] if o['table']][0]; print(len(t['rows']), t['storedRows'], t['totalRows'], t['rows'][-1][0])"` | `500 5000 5000 500` |
| 2 | `curl -s $H $A/runs/$RUN \| python3 -c "import json,sys; p=[o for o in json.load(sys.stdin)['outputs'] if o['name']=='$OUT'][0]['payload']; print(len(p['rows']), p['storedRows'], p['totalRows'])"` | `500 5000 5000` |
| 3 | `curl -s $H $A \| python3 -c "import json,sys; d=json.load(sys.stdin); print(max(len(o['table']['rows']) for b in d['blocks'] if b.get('result') for o in b['result']['outputs'] if o['table']) <= 500)"` | `True` |
| 4 | `curl -s $H $A/runs/$RUN/outputs/$OUT/csv \| wc -l` | `5001` |
| 5 | `curl -s $H "$A/runs/$RUN/outputs/$OUT/rows?offset=500&limit=1" \| python3 -c "import json,sys; print(json.load(sys.stdin)['rows'][0][0])"` | `501` |
| 6 | In the worktree: `cd services/titration && env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs dotnet test --filter "FullyQualifiedName~FirstWindow\|FullyQualifiedName~OutputCsv\|FullyQualifiedName~AnalysisExecutionConformance" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -5` | At least one `Passed!` line, no `Failed!`, no `No test matches` |
| 7 | In the worktree: `env PATH=/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin pnpm --filter @titration/web check 2>&1 \| tail -3` | Ends without an error line; exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing (the 5,000-row run is used by the validation of ticket 04-three-pages-and-copy)
```
