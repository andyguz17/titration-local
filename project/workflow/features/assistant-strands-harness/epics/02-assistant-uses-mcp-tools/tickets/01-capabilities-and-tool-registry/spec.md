# Ticket 01 · Capabilities and tool registry

Feature: `assistant-strands-harness` · Epic: `02-assistant-uses-mcp-tools` · Size: M · Depends on: `01-assistant-answers/02-send-message-stream`

## Read first

- `AGENTS.md` (rules 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0005-cqrs-and-clean-boundaries.md` (the catalog maps one to one onto handlers and MCP tools)
- `docs/design/modules/06-admin/brief.md`, A5 Assistant capabilities (the screen is the union of the module action catalogs; the Assistant cannot change its own capabilities)
- `docs/design/00-product-map.md` §5 (capabilities = the tool list)
- `services/assistant/src/conversation/` (the harness adapter from epic 01), `services/assistant/src/config/`
- Strands harness configuration reference (`tools`, `builtinTools`, `skills`, `mcpServers`); Strands TypeScript SDK `tool()` helper with Zod schemas

## Requirement

The service gains a feature module `capabilities` with the use case `ListCapabilities` (query + handler) and the endpoint `GET /capabilities` answering `{ "tools": [ { "name": string, "description": string, "source": "mcp"|"local"|"skill" } ], "sources": [ { "name": string, "status": "available"|"unavailable" } ], "skills": [ { "name": string } ] }`. Tools are sorted by name; the list reflects what the harness has loaded at the time of the call.

A registry of the service's own tools exists at `src/conversation/tools/` with an index that exports the list the harness receives (empty today) and a short README in that folder stating the convention: one file per tool, named after the action catalog, defined with the Strands `tool()` helper and a Zod input schema, delegating to a command or query handler and never containing business logic. One unit test proves a tool added to the registry appears in `ListCapabilities` with `source` `local`, using a test-only tool that is not registered in production.

The harness is created with `builtinTools` empty, and a start-up assertion fails the service with a clear line if any built-in tool (`shell`, `read`, `write`, `edit`, `web_fetch`, `web_search`, `programmatic_tool_caller`, `subagent`) appears among the loaded tools. The configured skills directory is created if missing and passed to the harness; `skills` in the response lists the skill folders found there (none today).

## Acceptance

1. Given the service runs, when `GET /capabilities`, then 200 with `tools` equal to `[]`, `sources` equal to `[]` (no MCP yet), `skills` equal to `[]`.
2. Given a folder `services/assistant/.agent/skills/example-skill/` containing a `SKILL.md` with a name line, when the service is restarted and `GET /capabilities`, then `skills` contains `{"name":"example-skill"}` and `tools` still contains no built-in tool names.
3. Given the test suite, when run, then a test shows a registered local tool listed with `source` `local`, and a test shows that the built-in assertion rejects a tool named `shell`.
4. Given `GET /capabilities` without headers, then 200 (capabilities are not Organization-scoped yet; the Admin brief will scope them by role later).

## Constraints

- The response shape is the contract the Admin A5 screen will read; no extra fields.
- Tool names reaching the outside use the catalog vocabulary; never "chat", "mapping", "tenant".
- The registry index is the only place the harness takes local tools from; no tool is registered inline in the adapter.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any real tool; the MCP source (ticket 02); skill content; per-role policy (does / proposes / not available).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
