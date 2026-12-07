# Validation 02 · A saved view is usable in the same conversation

Feature: `views-made-by-the-assistant` · Epic: `02-view-door` · Ticket: `02-usable-at-once`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200, mcp http://localhost:5360, HFS http://localhost:5370.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Preconditions

- The slot's HFS holds the Northgate sample **without its views**. Load it when `curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5370/Patient?_summary=count'` shows `"total":0` (it is safe to repeat; ids are fixed): `cd /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant && source /home/andres/Helios/titration/.claude/toolchain/env.sh && rm -rf /tmp/vmba-data && pnpm --filter @titration/fhir-load generate --out /tmp/vmba-data && rm /tmp/vmba-data/01-views.json && pnpm --filter @titration/fhir-load load /tmp/vmba-data --url http://localhost:5370 --organization northgate-health`. Ready when the same count is above 0.
- Other validators create views named `val_*` on this stack at the same time; ignore views you did not create.
- A kept profile exists: `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/views/profile` answers 200 (if the Organization has no view yet, step 1 creates the first one and step 3 still holds).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/views/profile > /tmp/val-u-before.json`; then, in one command line, curl -s -w '\n%{http_code}' -X POST -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" http://localhost:5362/analyses/views -d '{"definition":{"resourceType":"ViewDefinition","name":"val_u2_specimens","resource":"Specimen","status":"active","select":[{"column":[{"name":"id","path":"id","description":"The specimen id"},{"name":"status","path":"status","description":"The specimen status"}]}]}}' `&& curl -s -X POST -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' http://localhost:5362/code/diagnose -d '{"language":"sql","code":"select * from val_u2_specimens"}'` | The first answer ends with `201`; the second has no problem whose message mentions `val_u2_specimens` or `no view` |
| 2 | `curl -s -X POST -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' http://localhost:5362/code/diagnose -d '{"language":"sql","code":"select * from val_u2_missing"}'` | `problems` is not empty and one message names `val_u2_missing` as missing (the wording is the checker's, for example `no such table: val_u2_missing`) |
| 3 | Up to 12 times, 5 seconds apart: `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/views/profile \| grep -c val_u2_specimens` | A number above 0 within the 12 tries |
| 4 | If `/tmp/val-u-before.json` named a view other than `val_*`: compare that view's entry (its row count and columns) before and after | Same row count and same columns |
| 5 | `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/views \| grep -c val_u2_specimens` | A number above 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
for id in $(curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5370/ViewDefinition?name:contains=val_u2_&_elements=id' | grep -o '"id":"[^"]*"' | cut -d'"' -f4); do curl -s -X DELETE -H 'X-Tenant-ID: northgate-health' http://localhost:5370/ViewDefinition/$id; done; rm -f /tmp/val-u-before.json
```
