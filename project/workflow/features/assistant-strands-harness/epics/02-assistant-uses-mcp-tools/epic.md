# Epic 02 · Assistant uses MCP tools

Feature: `assistant-strands-harness` · Status: see `state.json`

## Goal

The Assistant discovers its tools from the repository's MCP server (`services/mcp`, today one tool, `ping`) and uses them inside a conversation; the tool call and its result show up as events in the stream. `GET /capabilities` lists every loaded tool with its origin and the state of each tool source. When the MCP server is not reachable the Assistant keeps answering without those tools and says the source is unavailable. The hook points for the service's own tools and for skills exist, empty, and the harness's built-in tools stay off.

## Why this is one testable unit

Everything is observable with `curl` against the Assistant and with the Aspire dashboard: the capabilities JSON, the tool events in the SSE stream, and the degraded state when the MCP resource is stopped from the dashboard.

## Start

```sh
pnpm install
cd apphost && aspire run
```

Set the `anthropic-api-key` parameter when Aspire asks for it (or in user secrets as `apphost/README.md` describes). Open the dashboard at `https://localhost:17040`. Ready when: resources `mcp` and `assistant` show Running and `http://localhost:3000/health` answers 200 with `"tools":{"mcp":"available"}`.

## Scenarios

### S1 · Capabilities list the MCP tools

- Given: Aspire runs with `mcp` and `assistant` healthy
- When: `GET http://localhost:3000/capabilities`
- Then: 200 with `tools` containing an entry `{"name":"ping","source":"mcp",...}` and no entry whose name is `shell`, `read`, `write`, `edit`, `web_fetch` or `web_search`; `sources` contains `{"name":"mcp","status":"available"}`; `local` tools is an empty list and `skills` is an empty list

### S2 · The Assistant calls ping

- Given: as S1
- When: `curl -N -X POST http://localhost:3000/conversations/tools-1/messages -H "Content-Type: application/json" -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -d "{\"text\":\"Call the ping tool once and tell me exactly what it returned.\"}"`
- Then: the stream contains one `event: tool.started` with data `name` `ping` and `source` `mcp`, then one `event: tool.finished` with `name` `ping`, then `text` deltas whose concatenation contains `pong`, then `event: done`

### S3 · Degraded when the MCP is down

- Given: as S1
- When: stop the `mcp` resource from the Aspire dashboard, wait until `GET /health` shows `"tools":{"mcp":"unavailable"}`, then `GET /capabilities` and the POST of S2 with conversation id `tools-2`
- Then: capabilities shows `sources` with `{"name":"mcp","status":"unavailable"}` and no `ping` tool; the POST still streams `text` deltas and ends with `event: done`, with no `tool.started` event; the assistant resource stays Running in the dashboard

### S4 · The MCP comes back

- Given: S3 was run
- When: start the `mcp` resource again from the dashboard, wait until health shows `"mcp":"available"`, then `GET /capabilities`
- Then: `ping` is listed again under `source` `mcp`, without restarting the assistant

### S5 · Tool calls are logged without text

- Given: S2 was run
- When: open the assistant logs in the dashboard
- Then: one structured line for the tool call with `tool` `ping`, `source` `mcp`, `conversationId` `tools-1`, `organizationId`, `userId`, `durationMs` and `outcome` `ok`; no line contains the message text

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-capabilities-and-tool-registry` | M | `01-assistant-answers/02-send-message-stream` | `GET /capabilities`, the registry of the service's own tools (empty) and the skills folder, built-in tools asserted off |
| `02-mcp-tool-source` | L | `01-capabilities-and-tool-registry` | MCP client over Streamable HTTP, Aspire reference and start order, tool events in the stream, degraded state and recovery |
