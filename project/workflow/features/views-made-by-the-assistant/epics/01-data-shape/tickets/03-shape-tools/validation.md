# Validation 03 · Tools that read the shape of the data

Feature: `views-made-by-the-assistant` · Epic: `01-data-shape` · Ticket: `03-shape-tools`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200, mcp http://localhost:5360, HFS http://localhost:5370.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5360/health` prints `200`.

## Preconditions

- The slot's HFS holds the Northgate sample **without its views**. Load it when `curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5370/Patient?_summary=count'` shows `"total":0` (it is safe to repeat; ids are fixed): `cd /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant && source /home/andres/Helios/titration/.claude/toolchain/env.sh && rm -rf /tmp/vmba-data && pnpm --filter @titration/fhir-load generate --out /tmp/vmba-data && rm /tmp/vmba-data/01-views.json && pnpm --filter @titration/fhir-load load /tmp/vmba-data --url http://localhost:5370 --organization northgate-health`. Ready when the same count is above 0.
- Other validators create views named `val_*` on this stack at the same time; ignore views you did not create.
- The mcp service speaks MCP over HTTP at `http://localhost:5360/mcp`. Each request below is `curl -s -X POST http://localhost:5360/mcp -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' -H 'X-Organization-Id: northgate-health' -d '<json>'`; if the first answer carries an `Mcp-Session-Id` header, send it back on the next ones after an `initialize` request (`{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"validator","version":"1"}}}`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Send `{"jsonrpc":"2.0","id":2,"method":"tools/list"}` | The answer names `titration_get_data_shape` and `titration_get_resource_shape`, each with a `description` and `annotations.readOnlyHint` true |
| 2 | Send `{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"titration_get_data_shape","arguments":{}}}` | The result text contains `Patient` and `Observation` with counts, and `isError` is not true |
| 3 | Send the same call for `titration_get_resource_shape` with `"arguments":{"resourceType":"Observation"}` | The result text contains `elements` and `codedValues`, and `isError` is not true |
| 4 | Send it again with `"resourceType":"Medication"` | The result text says the resource type holds no data (it contains `resource-type-not-found` or the words `no data`) |
| 5 | `cd /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant && source /home/andres/Helios/titration/.claude/toolchain/env.sh && pnpm --filter @titration/mcp test 2>&1 \| tail -5` | The run ends with 0 failed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
