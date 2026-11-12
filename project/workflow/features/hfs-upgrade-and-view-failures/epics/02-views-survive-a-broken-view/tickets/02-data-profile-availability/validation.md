# Validation 02 · The all-views profile keeps the other views

Feature: `hfs-upgrade-and-view-failures` · Epic: `02-views-survive-a-broken-view` · Ticket: `02-data-profile-availability`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100, HFS http://localhost:5270.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5262/health` prints `200`.

In the steps, `PROFILE` stands for `curl -s http://localhost:5262/analyses/views/profile -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"`.

## Preconditions

- The stack holds the seven sample views (it does after `stack.py up`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -o /dev/null -w '%{http_code}\n' http://localhost:5262/analyses/views/profile -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` | `200` |
| 2 | `PROFILE \| python3 -c "import json,sys; v=json.load(sys.stdin)['items']; print(len(v), sum(1 for x in v if x.get('problem')))"` | `7 0` |
| 3 | `curl -s -o /dev/null -w '%{http_code}\n' -X PUT http://localhost:5270/ViewDefinition/broken_view -H "X-Tenant-ID: northgate-health" -H "Content-Type: application/fhir+json" -d '{"resourceType":"ViewDefinition","id":"broken_view","url":"http://titration.helios/views/broken_view","name":"broken_view","status":"active","description":"Broken on purpose","resource":"Practitioner","select":[{"column":[{"name":"c","path":"nope()","type":"string"}]}]}'` | `201` or `200` |
| 4 | `curl -s -o /dev/null -w '%{http_code}\n' http://localhost:5262/analyses/views/profile -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` | `200` |
| 5 | `PROFILE \| python3 -c "import json,sys; v=json.load(sys.stdin)['items']; b=[x for x in v if x['name']=='broken_view'][0]; o=[x for x in v if x['name']!='broken_view']; print(len(v), b['problem'], sum(1 for x in o if x.get('problem')), all(x['rows']>0 for x in o))"` | `8 This view is not available right now. 0 True` |
| 6 | `curl -s -o /dev/null -w '%{http_code}\n' -X DELETE http://localhost:5270/ViewDefinition/broken_view -H "X-Tenant-ID: northgate-health"` | `200` or `204` |
| 7 | Step 2 again | `7 0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -o /dev/null -X DELETE http://localhost:5270/ViewDefinition/broken_view -H "X-Tenant-ID: northgate-health"
```
