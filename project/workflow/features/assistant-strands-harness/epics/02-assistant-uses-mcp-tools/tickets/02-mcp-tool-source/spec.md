# Ticket 02 · MCP tool source

Feature: `assistant-strands-harness` · Epic: `02-assistant-uses-mcp-tools` · Size: L · Depends on: `02-assistant-uses-mcp-tools/01-capabilities-and-tool-registry`

## Read first

- `AGENTS.md` (rules 2, 11, 12, 14, 15)
- `.agents/skills/backend/SKILL.md`, `.agents/skills/aspire-apphost/SKILL.md` (`WithReference`, `WaitFor`, `services__mcp__http__0`)
- `docs/decisions/0004-services-one-folder-each.md` (MCP over Streamable HTTP at `/mcp`; MCP auth is undecided and the server is localhost-only), `docs/decisions/0006-aspire-for-local-orchestration.md`
- `services/mcp/README.md`, `services/mcp/Program.cs`, `services/mcp/Tools/PingTool.cs` (read only)
- `apphost/apphost.cs`, `apphost/README.md`
- `services/assistant/src/conversation/` (harness adapter, SSE mapper, logging hooks), `src/capabilities/`, `src/config/`
- Strands TypeScript SDK: `McpClient` from `@strands-agents/sdk` with a transport from `@modelcontextprotocol/sdk` (`StreamableHTTPClientTransport`), passed in `tools`; `disconnect()`; harness `mcpServers` option. Verify in the installed version which of the two (harness `mcpServers` or SDK `McpClient`) supports Streamable HTTP and report it.

## Requirement

The Assistant connects to the repository's MCP server as a tool source named `mcp`. Its URL comes from typed configuration `ASSISTANT_MCP_URL`; under Aspire the `assistant` resource references `mcp` (`.WithReference(mcp)` and `.WaitFor(mcp)`) and the configuration reads the injected service address, appending `/mcp`. When `ASSISTANT_MCP_URL` is absent and no Aspire reference exists, the source is simply not configured and `sources` does not list it.

On start-up and then every 15 seconds (configurable `ASSISTANT_MCP_PROBE_SECONDS`), the service checks the source: it lists the tools; on success the tools are loaded into the harness with `source` `mcp` and the source is `available`; on failure the source is `unavailable`, its tools are removed, the Assistant keeps answering, and one structured warning line `assistant.tool_source` with `source`, `status` and `errorCode` is logged on each change of status (not on every probe). Recovery needs no restart. `GET /health` gains `tools: { mcp: "available" | "unavailable" }` (absent when not configured). `GET /capabilities` lists the MCP tools with their description from the server.

In a turn, a tool call is emitted in the stream as `event: tool.started` `{name, source}` then `event: tool.finished` `{name}` or `event: tool.failed` `{name, error}`, and logged as `assistant.tool_call` (ticket 04 of epic 01). Tool results flow back to the model; the Assistant's text follows.

## Acceptance

1. Given `cd apphost && aspire run` with `mcp` and `assistant` Running, when `GET /health`, then `"tools":{"mcp":"available"}`; when `GET /capabilities`, then `tools` contains `{"name":"ping","source":"mcp",...}` and `sources` contains `{"name":"mcp","status":"available"}`.
2. Given 1, when POSTing `Call the ping tool once and tell me exactly what it returned.` to `/conversations/tools-1/messages` with the headers, then the stream has `tool.started` with `name` `ping` and `source` `mcp`, then `tool.finished` `ping`, then `text` deltas containing `pong`, then `done`.
3. Given the `mcp` resource is stopped from the dashboard, when health is polled, then within 30 seconds `"tools":{"mcp":"unavailable"}`, `/capabilities` shows the source `unavailable` and no `ping`, the POST of 2 to `tools-2` still ends with `done` and has no `tool.started`, and the assistant resource is still Running.
4. Given `mcp` is started again, when health is polled, then within 30 seconds `available` and `ping` is listed again, without restarting the assistant.
5. Given 2 was run, when the assistant logs in the dashboard are read, then one `assistant.tool_call` line with `tool` `ping`, `source` `mcp`, `conversationId` `tools-1`, `outcome` `ok`, and no message text.
6. Given `apphost/README.md`, when read, then the assistant row says it references `mcp`.
7. Given `pnpm --filter @titration/assistant dev` alone without `ASSISTANT_MCP_URL`, when `GET /health`, then no `tools` field and `/capabilities` has `sources` `[]`.

## Constraints

- No literal URL or port: the MCP address comes from configuration or the Aspire reference only.
- The MCP client lives in infrastructure behind a `ToolSource` interface; the application layer sees tools with `name`, `description`, `source`.
- Probing must not spam logs: one line per status change.
- Tool inputs and outputs are never logged (rule 12).
- The MCP server is not changed in this ticket; `ping` is enough.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report (`@modelcontextprotocol/sdk` is expected).

## Out of scope

- MCP authentication (ADR 0004 says it must be decided before the server leaves localhost).
- New MCP tools, tool approval policies (`interventions`), per-role capabilities.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (a fake tool source for the handler and the SSE mapper; status change logging tested).
- `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green; `cd apphost && aspire run` shows every resource Running and healthy.
- The report states which Strands component provides the MCP client over Streamable HTTP and its version.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
