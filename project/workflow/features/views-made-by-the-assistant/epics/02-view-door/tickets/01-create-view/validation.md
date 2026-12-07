# Validation 01 · Save a view in HFS through one command

Feature: `views-made-by-the-assistant` · Epic: `02-view-door` · Ticket: `01-create-view`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200, mcp http://localhost:5360, HFS http://localhost:5370.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Preconditions

- The slot's HFS holds the Northgate sample **without its views**. Load it when `curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5370/Patient?_summary=count'` shows `"total":0` (it is safe to repeat; ids are fixed): `cd /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant && source /home/andres/Helios/titration/.claude/toolchain/env.sh && rm -rf /tmp/vmba-data && pnpm --filter @titration/fhir-load generate --out /tmp/vmba-data && rm /tmp/vmba-data/01-views.json && pnpm --filter @titration/fhir-load load /tmp/vmba-data --url http://localhost:5370 --organization northgate-health`. Ready when the same count is above 0.
- Other validators create views named `val_*` on this stack at the same time; ignore views you did not create.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -w '\n%{http_code}' -X POST -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" http://localhost:5362/analyses/views -d '{"definition":{"resourceType":"ViewDefinition","name":"val_c1_specimens","resource":"Specimen","status":"active","select":[{"column":[{"name":"id","path":"id","description":"The specimen id"},{"name":"status","path":"status","description":"The specimen status"}]}]}}'` | Last line `201`; the body has `name` `val_c1_specimens` and two columns `id` and `status` |
| 2 | `curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5370/ViewDefinition?name=val_c1_specimens'` | One entry; its resource has `url` `http://titration.helios/views/val_c1_specimens`, `status` `active`, and a `meta.tag` with `system` `http://titration.helios/tags` and `code` `made-by-assistant` |
| 3 | `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/views` | The list has an item named `val_c1_specimens` |
| 4 | `curl -s -w '\n%{http_code}' -X POST -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" http://localhost:5362/analyses/views -d '{"definition":{"resourceType":"ViewDefinition","name":"val_c1_specimens","resource":"Specimen","status":"active","select":[{"column":[{"name":"id","path":"id","description":"The specimen id"},{"name":"status","path":"status","description":"The specimen status"}]}]}}'` | Last line `422`; the body has a problem with code `name-taken` |
| 5 | `curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5370/ViewDefinition?name=val_c1_specimens&_summary=count'` | `total` is 1 |
| 6 | `curl -s -w '\n%{http_code}' -X POST -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" http://localhost:5362/analyses/views -d '{"definition":{"resourceType":"ViewDefinition","name":"status","resource":"Specimen","status":"active","select":[{"column":[{"name":"id","path":"id","description":"The specimen id"},{"name":"status","path":"status","description":"The specimen status"}]}]}}'` | Last line `422`; code `name-taken` (a column of `val_c1_specimens` is named `status`) |
| 7 | `curl -s -w '\n%{http_code}' -X POST -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" http://localhost:5362/analyses/views -d '{"definition":{"resourceType":"ViewDefinition","name":"Val-Bad Name","resource":"Specimen","status":"active","select":[{"column":[{"name":"id","path":"id","description":"The specimen id"},{"name":"status","path":"status","description":"The specimen status"}]}]}}'` | Last line `422`; code `invalid-definition` |
| 8 | `curl -s -w '\n%{http_code}' -X POST -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" http://localhost:5362/analyses/views -d '{"definition":{"resourceType":"ViewDefinition","name":"val_c1_nodesc","resource":"Specimen","status":"active","select":[{"column":[{"name":"id","path":"id","description":"The specimen id"},{"name":"status","path":"status"}]}]}}'` | Last line `422`; code `invalid-definition` |
| 9 | `curl -s -w '\n%{http_code}' -X POST -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" http://localhost:5362/analyses/views -d '{"definition":{"resourceType":"ViewDefinition","name":"val_c1_medications","resource":"Medication","status":"active","select":[{"column":[{"name":"id","path":"id","description":"The specimen id"},{"name":"status","path":"status","description":"The specimen status"}]}]}}'` | Last line `422`; code `no-data` |
| 10 | `curl -s -w '\n%{http_code}' -X POST -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" http://localhost:5362/analyses/views -d '{"definition":{"resourceType":"ViewDefinition","name":"val_c1_broken","resource":"Specimen","status":"active","select":[{"column":[{"name":"id","path":"id","description":"The specimen id"},{"name":"status","path":"status.where((","description":"The specimen status"}]}]}}'` | Last line `422`; code `not-answerable`; and `curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5370/ViewDefinition?name=val_c1_broken&_summary=count'` shows `total` 0 |
| 11 | `curl -s http://localhost:5362/openapi/v1.json \| grep -c CreateView` (if that address answers 404, `grep -c CreateView /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant/services/titration/openapi/titration.json`) | A number above 0 |
| 12 | Write a small script file that sends four POSTs like step 1's at the same moment (background `curl` with `&`, then `wait`), each with its own `Idempotency-Key` and the same definition renamed `val_c1_race`, printing each status code; run it once | Exactly one `201` and three `422`; a 422 body contains `name-taken`. Teardown: remove `val_c1_race` the way `val_c1_specimens` is removed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
for id in $(curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5370/ViewDefinition?name:contains=val_c1_&_elements=id' | grep -o '"id":"[^"]*"' | cut -d'"' -f4); do curl -s -X DELETE -H 'X-Tenant-ID: northgate-health' http://localhost:5370/ViewDefinition/$id; done
```
