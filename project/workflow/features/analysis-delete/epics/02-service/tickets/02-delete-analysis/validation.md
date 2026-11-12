# Validation 02 · Delete an analysis and everything stored under it

Feature: `analysis-delete` · Epic: `02-service` · Ticket: `02-delete-analysis`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, mcp http://localhost:5360, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/analysis-delete`.

## Preconditions

- The Northgate samples are seeded: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/analyses/tests-pending-at-discharge -H 'X-Organization-Id: northgate-health'` prints `200`.
- A draft exists, with its id and folder in `ID` and `F`: `curl -s -X POST http://localhost:5362/analyses -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" -d '{"name":"Delete test service","periodStart":"2026-07-01","periodEnd":"2026-09-30"}' > /tmp/analysis-delete-b.json; ID=$(python3 -c "import json; print(json.load(open('/tmp/analysis-delete-b.json'))['id'])"); F=$(python3 -c "import json; print(json.load(open('/tmp/analysis-delete-b.json'))['folderId'])")`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s "http://localhost:5362/analyses?folder=$F" -H 'X-Organization-Id: northgate-health' \| python3 -c "import json,sys; print(sum(x['id']=='$ID' for x in json.load(sys.stdin)['items']))"` | `1` |
| 2 | `curl -s -o /dev/null -w '%{http_code}' -X DELETE http://localhost:5362/analyses/$ID -H 'X-Organization-Id: other-org'` | `404` |
| 3 | `curl -s -w '%{http_code}' -X DELETE http://localhost:5362/analyses/$ID -H 'X-Organization-Id: northgate-health'` | `204` and nothing before it |
| 4 | `curl -s -w ' %{http_code}' http://localhost:5362/analyses/$ID -H 'X-Organization-Id: northgate-health'` | Ends with ` 404`; the body contains `"code":"analysis-not-found"` |
| 5 | Repeat step 1 | `0` |
| 6 | `curl -s -w ' %{http_code}' -X DELETE http://localhost:5362/analyses/$ID -H 'X-Organization-Id: northgate-health'` | Ends with ` 404`; the body contains `"code":"analysis-not-found"` |
| 7 | `curl -s -w ' %{http_code}' -X DELETE http://localhost:5362/analyses/tests-pending-at-discharge -H 'X-Organization-Id: northgate-health'` | Ends with ` 409`; the body contains `"code":"analysis_published"` and `"message":"Deprecate it first."` |
| 8 | `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/analyses/tests-pending-at-discharge -H 'X-Organization-Id: northgate-health'` | `200` |
| 9 | `curl -s http://localhost:5362/openapi/v1.json \| python3 -c "import json,sys; d=json.load(sys.stdin)['paths']['/analyses/{id}']['delete']; print(d['operationId'], sorted(d['responses']))"` | `DeleteAnalysis` and a list that contains `'204'`, `'404'` and `'409'` |
| 10 | In the worktree: `cd services/titration && env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs dotnet test --filter "FullyQualifiedName~DeleteAnalysis" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -5` | At least one `Passed!` line, no `Failed!`, no `No test matches` (these tests cover a deprecated analysis, a run in progress, the documents and their files, and the log line) |
| 11 | `grep -c 'DeleteAnalysis' services/titration/README.md` | `1` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
for i in $(curl -s "http://localhost:5362/analyses?folder=$F" -H 'X-Organization-Id: northgate-health' | python3 -c "import json,sys; print(' '.join(x['id'] for x in json.load(sys.stdin)['items'] if x['title'].startswith('Delete test')))"); do curl -s -o /dev/null -X DELETE http://localhost:5362/analyses/$i -H 'X-Organization-Id: northgate-health'; done; rm -f /tmp/analysis-delete-b.json
```
