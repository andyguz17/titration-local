# Validation 01 · Detect a query over the row limit and flag the table

Feature: `analysis-row-windows` · Epic: `02-cut-tables` · Ticket: `01-detect-and-flag`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py, after this ticket's apphost change). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/analysis-row-windows`.

## Preconditions

Run everything in one shell.

- `H="-H X-Organization-Id:northgate-health -H X-User-Id:validator -H Content-Type:application/json"`, `A=http://localhost:5362/analyses/tests-pending-at-discharge`, `B=tests-pending-at-discharge-b2`.
- `launch() { curl -s -X POST $H -H "Idempotency-Key: arw-$(date +%s%N)" -d '{"blockId":"'$B'","blocks":[{"id":"'$B'","code":"with recursive n(i) as (select 1 union all select i+1 from n where i < '$1') select i from n"}]}' $A/runs | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])"; }` (if the service answers 400 to that body, send only `{"blocks":[...]}`; the run may then end `failed` after block 2, and these steps read block 2 only).
- `table() { curl -s $H $A/runs/$1 | python3 -c "import json,sys; d=json.load(sys.stdin); b=[b for b in d['blocks'] if b['blockId']=='$B'][0]; o=[o for o in d['outputs'] if o['blockId']=='$B' and o['kind']=='table'][0]['payload']; print(b['status'], b['rowCount'], o['storedRows'], o['totalRows'], o['truncated'], o['totalRowsKnown'])"; }`
- `BIG=$(launch 100500)`; poll `curl -s $H $A/runs/$BIG` every 10 seconds for up to 5 minutes until block `$B` has ended.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `table $BIG` | `ok 100000 100000 100000 True False` |
| 2 | `curl -s $H $A \| python3 -c "import json,sys; d=json.load(sys.stdin); t=[o['table'] for b in d['blocks'] if b['id']=='$B' for o in b['result']['outputs'] if o['table']][0]; print(t['storedRows'], t['truncated'], t['totalRowsKnown'])"` | `100000 True False` |
| 3 | `SMALL=$(launch 5000)`; poll until block `$B` has ended; `table $SMALL` | `ok 5000 5000 5000 False True` |
| 4 | `curl -s http://localhost:5362/openapi/v1.json \| python3 -c "import json,sys; p=json.load(sys.stdin)['components']['schemas']['Table']['properties']; print(all(k in p for k in ('storedRows','truncated','totalRowsKnown','totalRows')))"` | `True` |
| 5 | `curl -s -o /tmp/arw-big.csv -w '%{http_code}' $H "$A/runs/$BIG/outputs/$(curl -s $H $A/runs/$BIG \| python3 -c "import json,sys; print([o['name'] for o in json.load(sys.stdin)['outputs'] if o['blockId']=='$B' and o['kind']=='table'][0])")/csv"; wc -l < /tmp/arw-big.csv` | `200` and `100001` (the header and 100,000 rows) |
| 6 | In the worktree: `grep -c 'HFS_SOF_SQLQUERY_MAX_ROWS' apphost/apphost.cs infra/compose/compose.yaml` | Each file prints `1` or more |
| 7 | In the worktree: `grep -n '2026-11-11' docs/decisions/0014-titration-service.md` | At least one line, and it mentions the row cap or `truncated` |
| 8 | In the worktree: `cd services/titration && env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs dotnet test --filter "FullyQualifiedName~SqlBlockExecutor\|FullyQualifiedName~Truncated\|FullyQualifiedName~StoredRows" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -5` | At least one `Passed!` line, no `Failed!`, no `No test matches` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
rm -f /tmp/arw-big.csv
curl -s -X POST $H -H "Idempotency-Key: arw-restore-$(date +%s%N)" -d '{}' $A/runs   # the seeded code runs again and becomes the latest result
```
