# Validation 03 · The tool that saves a view

Feature: `views-made-by-the-assistant` · Epic: `02-view-door` · Ticket: `03-create-view-tool`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200, mcp http://localhost:5360, HFS http://localhost:5370.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5360/health` prints `200`.

## Preconditions

- The slot's HFS holds the Northgate sample **without its views**. Load it when `curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5370/Patient?_summary=count'` shows `"total":0` (it is safe to repeat; ids are fixed): `cd /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant && source /home/andres/Helios/titration/.claude/toolchain/env.sh && rm -rf /tmp/vmba-data && pnpm --filter @titration/fhir-load generate --out /tmp/vmba-data && rm /tmp/vmba-data/01-views.json && pnpm --filter @titration/fhir-load load /tmp/vmba-data --url http://localhost:5370 --organization northgate-health`. Ready when the same count is above 0.
- Other validators create views named `val_*` on this stack at the same time; ignore views you did not create.
- MCP requests are sent as in `epics/01-data-shape/tickets/03-shape-tools/validation.md`, Preconditions (same address, headers and `initialize`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Send `{"jsonrpc":"2.0","id":2,"method":"tools/list"}` | The answer names `titration_create_view` with a `description`, and its `annotations.readOnlyHint` is false or absent |
| 2 | Call `titration_create_view` with the `definition` of step 1 of `epics/02-view-door/tickets/01-create-view/validation.md`, named `val_t3_specimens` (the argument name is the one `tools/list` shows in its input schema) | `isError` is not true and the result text contains `val_t3_specimens` |
| 3 | `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/views \| grep -c val_t3_specimens` | A number above 0 |
| 4 | Send the same call again | The result text contains `name-taken` |
| 5 | `cd /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant && source /home/andres/Helios/titration/.claude/toolchain/env.sh && pnpm --filter @titration/mcp test 2>&1 \| tail -5` | The run ends with 0 failed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
for id in $(curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5370/ViewDefinition?name:contains=val_t3_&_elements=id' | grep -o '"id":"[^"]*"' | cut -d'"' -f4); do curl -s -X DELETE -H 'X-Tenant-ID: northgate-health' http://localhost:5370/ViewDefinition/$id; done
```
