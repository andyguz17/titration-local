# Validation 01 · The delete rules in one place and the preview of a deletion

Feature: `analysis-delete` · Epic: `02-service` · Ticket: `01-delete-rules-and-preview`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, mcp http://localhost:5360, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/analysis-delete`.

## Preconditions

- The Northgate samples are seeded: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/analyses/tests-pending-at-discharge -H 'X-Organization-Id: northgate-health'` prints `200`.
- A draft exists and its id is in `ID`: `ID=$(curl -s -X POST http://localhost:5362/analyses -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" -d '{"name":"Delete test preview","periodStart":"2026-07-01","periodEnd":"2026-09-30"}' | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])")`. Keep `ID` in the same shell for the steps below (or write it to `/tmp/analysis-delete-id` and read it back).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s http://localhost:5362/analyses/$ID -H 'X-Organization-Id: northgate-health' \| python3 -c "import json,sys; d=json.load(sys.stdin); print('deleteBlocked' in d, d['deleteBlocked'])"` | `True None` |
| 2 | `curl -s http://localhost:5362/analyses/tests-pending-at-discharge -H 'X-Organization-Id: northgate-health' \| python3 -c "import json,sys; print(json.load(sys.stdin)['deleteBlocked'])"` | `published` |
| 3 | `F=$(curl -s http://localhost:5362/analyses/tests-pending-at-discharge -H 'X-Organization-Id: northgate-health' \| python3 -c "import json,sys; print(json.load(sys.stdin)['folderId'])"); curl -s "http://localhost:5362/analyses?folder=$F" -H 'X-Organization-Id: northgate-health' \| python3 -c "import json,sys; i=json.load(sys.stdin)['items']; print(all('deleteBlocked' in x for x in i), [x['deleteBlocked'] for x in i if x['id']=='tests-pending-at-discharge'])"` | `True ['published']` |
| 4 | `curl -s http://localhost:5362/analyses/$ID/delete-preview -H 'X-Organization-Id: northgate-health' \| python3 -c "import json,sys; d=json.load(sys.stdin); print(d['title'], d['allowed'], d['reason'], d['runs'], d['documents'], type(d['versions']).__name__, 'owner' in d)"` | `Delete test preview True None 0 0 int True` |
| 5 | `curl -s http://localhost:5362/analyses/tests-pending-at-discharge/delete-preview -H 'X-Organization-Id: northgate-health' \| python3 -c "import json,sys; d=json.load(sys.stdin); print(d['allowed'], d['reason'], d['versions'] >= 1)"` | `False published True` |
| 6 | `curl -s -w ' %{http_code}' http://localhost:5362/analyses/no-such-analysis/delete-preview -H 'X-Organization-Id: northgate-health'` | Ends with ` 404` and the body contains `"code":"analysis-not-found"` |
| 7 | `curl -s -w ' %{http_code}' http://localhost:5362/analyses/$ID/delete-preview -H 'X-Organization-Id: other-org'` | Ends with ` 404` and the body contains `"code":"analysis-not-found"` |
| 8 | `curl -s http://localhost:5362/openapi/v1.json \| python3 -c "import sys; t=sys.stdin.read(); print('PreviewDeleteAnalysis' in t, 'deleteBlocked' in t)"` | `True True` |
| 9 | In the worktree: `cd services/titration && env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs dotnet test --filter "FullyQualifiedName~PreviewDeleteAnalysis" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -5` | At least one `Passed!` line, no `Failed!`, no `No test matches` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing (the draft "Delete test preview" is removed by the validation of ticket 02-delete-analysis)
```
