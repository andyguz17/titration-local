# Assistant on the Strands harness

Slug: `assistant-strands-harness` · Created: 2026-10-19 · Branch: `feat/assistant-strands-harness`

## Request

> En este repositorio debemos habilitar un Harness Multiproposito para nuestro proyecto, vamos a ir posteriormente anadiendo funcionalidad con skills y demas, epr on ecesitamos conectar el Harness Inicial del proytecto para el Asistente de Titration, Hemos decidido ir con Strands para tener un Harness armado listo para poder probar y no tener que preocuparnos por ciertas cosas como manejo de memoria, invocacion de tools entre otras cosas

Translation: in this repository we must enable a multipurpose harness for the project. We will add functionality later through skills and more, but first we need to connect the project's initial harness for the Titration Assistant. We decided on Strands so that we have an assembled harness ready to try, without worrying about things like memory handling and tool invocation.

## Understanding

When this is done the Assistant service answers a message. A person sends text to a conversation and sees the reply stream back word by word, produced by Claude through the Anthropic API, with the conversation remembered between calls and between restarts. The Assistant discovers its tools from the repository's MCP server, lists what it can do, and keeps working in a degraded mode when the model key or the MCP server is missing. Conversations end up in PostgreSQL, the project's database. The hooks for what comes next (the service's own tools, skills, sub-agents, a knowledge store) exist by name and place, empty.

## Scope

In:
- The Strands harness (`@strands-agents/harness`, TypeScript) runs inside `services/assistant` with the Anthropic model provider; built-in harness tools and long-term memory are off.
- `POST /conversations/{id}/messages` streams the Assistant's reply as Server-Sent Events; `GET /conversations/{id}` returns the stored history.
- `GET /health` reports the model, tool source and database state; the service never refuses to start because one of them is missing.
- `GET /capabilities` lists the loaded tools with their origin; the MCP server of the repository is the first tool source, wired through Aspire.
- Conversations persist in PostgreSQL under Aspire, scoped to Organization and user.
- ADR 0010 (Strands harness for the Assistant) and ADR 0011 (PostgreSQL as the services' database).
- The NestJS generator's "Hello World" controller is removed.

Out:
- Connecting `apps/web` or `apps/mvp` to the service: the web is a placeholder and the demo stays mocked.
- Authentication and roles: only two request headers identify the Organization and the user.
- Real catalog tools: only what the MCP server exposes today (`ping`).
- Long-term memory, skills with content, sub-agents, the document/knowledge store: only the hook points exist.
- Interrupting the Assistant mid-reply.
- Deployment: the droplet keeps serving the static demo only.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Which Strands layer: the assembled harness or the bare SDK? | The harness (`@strands-agents/harness`, `createHarness`), with the rule to step down to the SDK one piece at a time when a default does not fit | It is exactly the "assembled harness" asked for: sessions, skills folder, MCP servers and tool approval come ready. Its built-in tools (shell, read, write, edit, web) must be switched off explicitly |
| 1b | Runtime and workspace | TypeScript inside `services/assistant` (NestJS 12, ESM); no Python workspace | ADR 0004 fixes the Assistant on NestJS; the Strands TypeScript SDK is stable (1.20.0, Node 22+, the repo pins Node 26) and ships Anthropic, streaming, MCP client and conversation management |
| 2 | Model provider | Anthropic API directly; key `ANTHROPIC_API_KEY` as an Aspire secret parameter; model id `claude-haiku-5-5` by default (Opus until 2026-10-20, changed for cost), configurable | One key, no AWS account; switching provider later is configuration. The key will be obtained after the scaffolding exists |
| 3 | Contract from the outside | `POST /conversations/{id}/messages` streaming SSE events; `GET /conversations/{id}` for the history | The Shell dock streams word by word; more endpoints will follow, this is the main one |
| 4 | Where conversations live | PostgreSQL, the project's database. If the harness cannot take a custom store, an S3-type object store is an accepted alternative. Order: file sessions first (git-ignored, configured path), then PostgreSQL as the last epic, files removed | Lets the harness be tried before Docker and a schema exist, and surfaces harness limits early |
| 5 | Long-term memory across conversations | Off. Later it will be per user, never global; experimental | No brief designs it; a clinical assistant must not keep patient data outside the conversation |
| 6 | Tools in this version | Connected to the repository's MCP server (today `ping`). Hook points for the service's own client tools, skills folder and sub-agents exist, empty | ADR 0005: catalog actions map to MCP tools; the service will have many own tools later, so the architecture must be solid now |
| 7 | Who speaks, for which Organization | Two required headers, `X-Organization-Id` and `X-User-Id`; 400 without them; a conversation belongs to (Organization, id); another Organization's conversation answers 404 | Roles are not defined; this is the minimum placeholder that honours "every query is scoped to the Organization" and avoids migrating stored conversations later |
| 8 | When something is missing | Start always, degrade by parts: no key → `/health` says model not configured and messages answer 503 `assistant_unavailable`; MCP down → `/capabilities` shows the source unavailable and the conversation works without its tools; a tool fails → `tool.failed` event and the Assistant continues | "If the agent has no access to the MCP it is degraded, there is no need to make it fall" |
| 9 | Logging and base prompt (given by the rules) | One structured log line per model call and per tool call with conversation, Organization and user ids, model, tokens, duration and outcome; never message text. A short English base prompt file in the service with the product vocabulary and "proposes, never acts without acceptance" | AGENTS.md rule 12; Admin brief shows model and tokens only in Audit; `docs/reference/09-llm-assisted-authoring.md` |
| 10 | What is out | The list under Scope › Out | Keeps the implementer inside the scaffolding |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `services/assistant` | The harness, the conversation feature, config, health, capabilities, logging, the store | `AGENTS.md` (rules 1, 2, 9, 11, 12, 14, 15), `.agents/skills/backend/SKILL.md`, `services/assistant/README.md`, `services/assistant/src/health/`, `docs/decisions/0004-services-one-folder-each.md`, `docs/decisions/0005-cqrs-and-clean-boundaries.md` |
| `apphost/` | Secret parameter for the key, reference from assistant to mcp, PostgreSQL resource | `.agents/skills/aspire-apphost/SKILL.md`, `apphost/apphost.cs`, `apphost/README.md`, `docs/decisions/0006-aspire-for-local-orchestration.md` |
| `services/mcp` | Read only: the Streamable HTTP endpoint at `/mcp` and the `ping` tool the Assistant will call | `services/mcp/README.md`, `services/mcp/Program.cs`, `services/mcp/Tools/PingTool.cs` |
| `docs/decisions/` | ADR 0010 and ADR 0011 plus index rows | `docs/decisions/README.md`, `docs/decisions/0000-template.md` |
| Design context | The Assistant's behaviour and vocabulary | `docs/design/00-product-map.md` §5, `docs/design/modules/00-shell/brief.md` (Agent interactions, states), `docs/design/modules/06-admin/brief.md` (A5 Assistant capabilities, LLM call audit), `docs/reference/09-llm-assisted-authoring.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-assistant-answers` | The Assistant answers over SSE with Claude through Anthropic, starts degraded without a key, and remembers the conversation across calls and restarts | 5 |
| `02-assistant-uses-mcp-tools` | The Assistant discovers the repository MCP server's tools, lists them in `/capabilities` with origin and status, and keeps working when the MCP is down | 2 |
| `03-conversations-in-postgresql` | Conversations live in PostgreSQL under Aspire; the file store is gone | 3 |

## Design gaps recorded

Rows 56, 57 and 58 added to `docs/design/05-pending.md`:
- 56: Assistant long-term memory, per user and never global; experimental, off until designed.
- 57: Skills and prompts at Organization level versus user level.
- 58: Identity of the user in Assistant calls until authentication exists (two headers as placeholder).

## Open questions

None. The briefing does not end with open questions.
