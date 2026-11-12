# Validation 02 · The MCP tools format the code they carry

Feature: `code-editor-assist` · Epic: `03-assistant-deliveries-formatted` · Ticket: `02-mcp-tools-format`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` prints 200. The MCP answers at http://localhost:5560.

## Preconditions

- An analysis with a Query block, a Compute block and a Chart block exists: `curl -s http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` lists the seeded samples; use the first one whose blocks include the three types and note its id as A (open `http://localhost:5574`, Analyses, that analysis, Editor).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -X POST http://localhost:5562/analyses/A/blocks -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d '{"type":"chart","title":"cea direct","code":"{\"schemaVersion\":1,\"kind\":\"line\"}"}'` (use the request shape the OpenAPI document `http://localhost:5562/openapi/v1.json` gives for adding a block) then `curl -s http://localhost:5562/analyses/A -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` | the block titled `cea direct` has a `code` with no `\n` in it: stored as sent |
| 2 | Call the MCP tool `titration_add_block` on analysis A with type chart, title `cea mcp` and code `{"schemaVersion":1,"kind":"line","id":"cea","title":"cea"}` (through the MCP endpoint at `http://localhost:5560` with an MCP client call, for example `npx -y @modelcontextprotocol/inspector --cli http://localhost:5560/mcp --method tools/call --tool-name titration_add_block --tool-arg ...`, passing the Organization header the server requires), then `curl -s http://localhost:5562/analyses/A -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` | the block titled `cea mcp` has a `code` that starts with `{{\n  \"schemaVersion\": 1,` |
| 3 | Call `titration_add_block` again with title `cea broken` and code `{"schemaVersion":1,` | the tool result text contains `was not formatted`; the block `cea broken` is stored with exactly `{"schemaVersion":1,` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the blocks titled `cea direct`, `cea mcp` and `cea broken` from analysis A (Block actions, Delete block, or the delete-block endpoint).
```
