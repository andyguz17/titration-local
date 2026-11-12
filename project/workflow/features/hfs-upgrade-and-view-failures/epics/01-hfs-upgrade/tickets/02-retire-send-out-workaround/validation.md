# Validation 02 · The original send-out expression

Feature: `hfs-upgrade-and-view-failures` · Epic: `01-hfs-upgrade` · Ticket: `02-retire-send-out-workaround`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100, HFS http://localhost:5270. Run file commands in /home/andres/Helios/titration/.claude/worktrees/hfs-upgrade-and-view-failures.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5270/health` prints `200`.

## Preconditions

- The stack was started after this ticket's change, so its HFS holds the views the package generates now.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `python3 -c "import json; b=json.load(open('infra/compose/seed/views.json',encoding='utf-8')); v=[e['resource'] for e in b['entry'] if e['resource'].get('name')=='test_catalog'][0]; print([c['path'] for s in v['select'] for c in s['column'] if c['name']=='is_send_out'][0])"` | `iif(extension.where(url = 'http://titration.helios/ext/send-out').valueBoolean, 'Yes', 'No')` |
| 2 | `grep -c "valueBoolean = true" infra/compose/seed/views.json packages/fhir-load/src/views.ts \| grep -vc ":0$"` | `0` |
| 3 | `pnpm --filter @titration/fhir-load views ../../infra/compose/seed/views.json >/dev/null && git status --short infra/compose/seed/views.json \| wc -l` | `0` |
| 4 | `pnpm --filter @titration/fhir-load test >/dev/null 2>&1; echo $?` | `0` |
| 5 | `SQL='select is_send_out, count(*) as n from test_catalog group by is_send_out order by 1'; curl -s -w '\n%{http_code}' -X POST 'http://localhost:5270/$sql-run' -H "X-Tenant-ID: northgate-health" -H "Content-Type: application/fhir+json" -d "{\"resourceType\":\"Parameters\",\"parameter\":[{\"name\":\"_format\",\"valueCode\":\"json\"},{\"name\":\"subjectResource\",\"resource\":{\"resourceType\":\"Library\",\"status\":\"active\",\"type\":{\"coding\":[{\"system\":\"https://sql-on-fhir.org/ig/CodeSystem/LibraryTypesCodes\",\"code\":\"sql-query\"}]},\"content\":[{\"contentType\":\"application/sql\",\"data\":\"$(printf '%s' "$SQL" \| base64 -w0)\"}],\"relatedArtifact\":[{\"type\":\"depends-on\",\"label\":\"test_catalog\",\"resource\":\"http://titration.helios/views/test_catalog\"}]}}]}"` | Last line `200`; the JSON above it has one or two rows, each `is_send_out` is `"Yes"` or `"No"`, each `n` is 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
