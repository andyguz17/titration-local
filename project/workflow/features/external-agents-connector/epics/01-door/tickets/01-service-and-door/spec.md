# Ticket 01 · The service and its door

Feature: `external-agents-connector` · Epic: `01-door` · Size: L · Depends on: none

## Read first

- `AGENTS.md` (rules 2, 7, 8, 9, 11, 12, 13, 14) and `.agents/skills/backend/SKILL.md`, `.agents/skills/repo-hygiene/SKILL.md`, `.agents/skills/aspire-apphost/SKILL.md`
- `docs/decisions/0053-one-door-for-external-agents.md`
- `docs/modules/14-external-agents/connector-analyses/brief.md`: "The tools" (answer of every tool, `guide`), "States", "Contracts and data", "Security"
- `services/assistant/` as the model of a NestJS workspace here: `package.json`, `tsconfig*.json`, `nest-cli.json`, `vitest.config.ts`, `turbo.json`, `Dockerfile`, `src/main.ts`, `src/config/app-config.ts`, `src/health/`, `src/correlation/`
- `services/assistant/src/conversation/study-connector/`: a stateless Streamable HTTP MCP endpoint inside NestJS (one server per request)
- `apphost/apphost.cs` (the `assistantEnabled` block) and `apphost/README.md`

## Requirement

A new workspace `services/connector` (`@titration/connector`, NestJS 12, TypeScript, the same toolchain and versions as `services/assistant`, no database) that is the door for outside agents:

1. **Service.** Port 3020 (`PORT`). `GET /health` answers `{status, service: "titration-connector", version, uptime_seconds, started_at, timestamp, keys: <number of keys>, upstreams: {titration, assistant, mcp, web, renderer: "configured" | "missing"}}`.
2. **Typed configuration**, read once at start, in the Assistant's style: `CONNECTOR_KEYS` (JSON array of `{id, sha256, organizationId, userId, role, agent}`; `sha256` is the hex SHA-256 of the key; `role` is `viewer` or `editor`; `agent` is the name of the outside agent, such as "Claude"), `CONNECTOR_PUBLIC_URL` (the address of the web, for links), `CONNECTOR_MCP_URL`, `CONNECTOR_PAGE_RENDERER_URL`, and `services__titration__http__0`, `services__assistant__http__0`, `services__web__http__0`. The service refuses to start, with one plain sentence, when `CONNECTOR_KEYS` is absent, empty or malformed, or two keys share an id. A missing upstream does not stop the start.
3. **The door.** `POST /mcp`: stateless Streamable HTTP, one MCP server per request, server name "Titration". `GET` and `DELETE` answer 405 as the Study connector does. Before anything else the request must carry `Authorization: Bearer <key>` whose SHA-256 equals a configured one, compared in constant time; otherwise 401 with `WWW-Authenticate: Bearer` and a body with no detail. When an `Origin` header is present it must be the origin of `CONNECTOR_PUBLIC_URL` or `https://claude.ai`, `https://claude.com`, `https://chatgpt.com`; otherwise 403. Body limit 2 MB.
4. **The caller.** A valid key gives `Caller {keyId, organizationId, userId, role, agent, correlationId}`. Nothing the request sends can set the Organization or the user.
5. **A tool of the door** is one class per tool behind one port, registered so that later tickets add a tool by adding a provider: `name`, `title`, `description`, a zod input schema, `changes: boolean`, and `handle(input, caller): Promise<DoorAnswer>`. The door lists them with MCP annotations (`readOnlyHint` = not `changes`, `destructiveHint: false`) and their titles.
6. **The answer of every tool** is `DoorAnswer {summary, data?, trust?, problems?, next?, link?}` as the brief defines it, sent as one JSON text block and as `structuredContent`. `link` is a full address: `CONNECTOR_PUBLIC_URL` joined with a path. A tool that throws `DoorFailure(sentence)` answers an MCP tool error with that sentence; any other error answers "Titration could not do that just now." and is logged with the correlation id. An answer whose JSON is over 100,000 characters is an internal error of the tool (tools cut their own answers).
7. **A limit per key:** at most 3 tool calls of one key run at the same time; a fourth answers a tool error "Three pieces of work are already running for this connection. Wait for one to end."
8. **The tool `guide`** (reads only): input `{subjects: string[]}` (1 to 7, each one of the guides there are). Guides are Markdown files `services/connector/guides/<subject>.md` with frontmatter `name`, `description`, `sources` (a list of repo paths); they are loaded once at start. The answer's `data` is `{guides: [{subject, text, code}]}`, `code` being the first 12 hex characters of the SHA-256 of the file's text; an unknown subject is a problem that lists the subjects there are. A port `GuideLibrary` exposes `subjects()`, `read(subject)` and `codeOf(subject)` for later tickets.
9. **Logs:** one structured line per tool call, `connector.tool`: `tool`, `keyId`, `organizationId`, `userId`, `correlationId`, `status` (`ok`, `problems`, `failed`), `durationMs`. One line per refused request with the reason (`no_key`, `bad_key`, `origin`), never the key. Never inputs or outputs of a tool.
10. **Aspire.** `apphost/apphost.cs`: the connector starts only with `--Connector:Enabled=true` and only when the Assistant is enabled too (it needs `mcp` and `assistant`); fixed port 3020, health check on `/health`, references to titration, assistant, mcp (`CONNECTOR_MCP_URL` = its `/mcp`) and web, `CONNECTOR_PUBLIC_URL` = the web's endpoint, and `CONNECTOR_KEYS` from an Aspire parameter (secret). Row in `apphost/README.md`. `pnpm dev` at the root does not start it.
11. **Repo.** A row for `connector` in the `services/` line of the map in `AGENTS.md`, a short `services/connector/README.md` (run, configuration, the door, how a tool is added, how a key is made with `openssl`), and its own CI job in `.github/workflows/ci.yml` with a filter of its own (the shared files and `services/connector/**`) that runs its check and its tests.

## Acceptance

1. With two keys configured, `GET /health` answers 200 with `keys: 2`.
2. `POST /mcp` with no `Authorization`, or with a wrong key, answers 401 and the same body in both cases.
3. With a valid key, MCP `tools/list` names `guide` with `readOnlyHint: true`.
4. `tools/call guide {subjects: [<a guide>]}` answers `summary` and `data.guides[0]` with its `text` and a 12-character `code`; the same call twice gives the same code.
5. `tools/call guide {subjects: ["nope"]}` answers `problems` listing the subjects there are, and is not an MCP error.
6. The service started without `CONNECTOR_KEYS` exits with a sentence that names the setting.
7. A request with `Origin: https://evil.example` and a valid key answers 403.

## Constraints

- Nothing under `services/titration`, `services/assistant`, `services/mcp`, `apps/web` changes. No dependency that `services/assistant` does not already have, except what the report names and why.
- `services/connector/guides/` belongs to the orchestrator: create nothing there. Tests use guides of their own in a temporary folder; the service starts with an empty library when the folder has no guide.
- Features in folders, one handler per use case, validation at the edge, typed configuration (skill `backend`).
- No name of an internal tool, internal address or stack trace in any answer of the door.
- Vocabulary: Organization, never tenant. English everywhere.

## Out of scope

- Any tool other than `guide`; clients of titration, assistant or mcp (ticket 02); the page renderer; Compose, Caddy and the release (epic 06).

## Definition of done

- Tests for the new behaviour pass: the key check, the origin check, the limit per key, the envelope and its failures, the guide library and its code, the configuration refusals.
- `pnpm --filter @titration/connector check` and `pnpm --filter @titration/connector test` are green; `dotnet build apphost` (or the AppHost's own check in its README) still passes.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
