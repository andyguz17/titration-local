# Validation 02 · MCP tool source

Feature: `assistant-strands-harness` · Epic: `02-assistant-uses-mcp-tools` · Ticket: `02-mcp-tool-source`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
cd apphost && aspire run
```

When Aspire asks for the `anthropic-api-key` parameter, give the real key from the environment. Open `https://localhost:17040`.

Ready when: resources `mcp` and `assistant` show Running and `GET http://localhost:3000/health` answers 200 with `"tools":{"mcp":"available"}`.

## Preconditions

- A valid `ANTHROPIC_API_KEY` is available; otherwise report `step 0: no API key available`.
- `H` stands for `-H "Content-Type: application/json" -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s http://localhost:3000/capabilities` | `tools` contains an entry with `"name":"ping"` and `"source":"mcp"`; `sources` contains `{"name":"mcp","status":"available"}` |
| 2 | `curl -s -N -X POST http://localhost:3000/conversations/tools-1/messages H -d "{\"text\":\"Call the ping tool once and tell me exactly what it returned.\"}"` | In order: an `event: tool.started` with `"name":"ping"` and `"source":"mcp"`; an `event: tool.finished` with `"name":"ping"`; `event: text` deltas whose concatenation contains `pong`; a final `event: done` |
| 3 | In the dashboard, stop the `mcp` resource. Poll `curl -s http://localhost:3000/health` every 5 seconds for up to 30 seconds | Reaches `"tools":{"mcp":"unavailable"}`; `"status":"ok"` stays |
| 4 | `curl -s http://localhost:3000/capabilities` | `sources` contains `{"name":"mcp","status":"unavailable"}`; no tool named `ping` |
| 5 | `curl -s -N -X POST http://localhost:3000/conversations/tools-2/messages H -d "{\"text\":\"Call the ping tool once and tell me exactly what it returned.\"}"` | The stream contains no `tool.started` and ends with `event: done`; in the dashboard `assistant` is still Running |
| 6 | In the dashboard, start the `mcp` resource. Poll health every 5 seconds for up to 30 seconds, then `curl -s http://localhost:3000/capabilities` | Health reaches `"mcp":"available"`; `ping` is listed again with `"source":"mcp"`; the assistant resource was not restarted (its start time in the dashboard is unchanged) |
| 7 | Open the `assistant` resource's console logs in the dashboard and search for `assistant.tool_call` | One line with `"tool":"ping"`, `"source":"mcp"`, `"conversationId":"tools-1"`, `"outcome":"ok"`; the phrase `Call the ping tool` appears in no log line |
| 8 | Search the same logs for `assistant.tool_source` | Exactly two lines: one with `"status":"unavailable"` and one with `"status":"available"` after it (the start-up probe may add one more `available` before them) |
| 9 | Open `apphost/README.md` | The `assistant` row mentions that it references `mcp` |
| 10 | Stop Aspire. In a shell with `ANTHROPIC_API_KEY` set and `ASSISTANT_MCP_URL` not set, run `pnpm --filter @titration/assistant dev`; `curl -s http://localhost:3000/health` and `curl -s http://localhost:3000/capabilities` | Health has no `tools` field; capabilities `sources` is `[]` |
| 11 | `pnpm --filter @titration/assistant check`, `test`, `test:e2e` | All exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
Stop the dev server and aspire run with Ctrl+C.
Delete services/assistant/.agent/sessions.
```
