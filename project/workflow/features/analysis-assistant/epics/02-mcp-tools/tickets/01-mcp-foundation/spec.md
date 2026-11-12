# Ticket 01 · MCP foundation

Feature: `analysis-assistant` · Epic: `02-mcp-tools` · Size: M · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decisions 2 and 8)
- `AGENTS.md` (rules 1, 2, 3, 9, 11, 12, 13, 14)
- `.agents/skills/backend/SKILL.md` (MCP tools delegate; no logic inside the tool method), `.agents/skills/aspire-apphost/SKILL.md`
- `docs/decisions/0004-services-one-folder-each.md`, `0005-cqrs-and-clean-boundaries.md`, `0015-openapi-contract-titration-web.md` (`GET /openapi/v1.json`, the git-ignored `services/titration/openapi/titration.json` the build writes)
- `services/mcp/Program.cs`, `Tools/PingTool.cs`, `README.md`, `package.json`, `appsettings*.json`
- `services/titration/README.md` (port 5162, `X-Organization-Id` on every route, HFS is private to titration), `services/titration/Titration.Infrastructure/Hfs/HfsCalls.cs` (how HFS is called: tenant header, `$sql-run`, ViewDefinition search)
- `services/ServiceDefaults/README.md`

## Requirement

`services/mcp` becomes the typed gateway to Titration and HFS, organized so the two never mix.

Layout:
- `Titration/`: `TitrationClient` generated from Titration's OpenAPI document at build time (Kiota or NSwag, whichever the .NET 10 SDK runs without a global install; stated in the README), the generated code git-ignored like `titration.json`; one static tool class per area (`LibraryTools`, `BlockTools`, `RunTools`, `ViewTools`, `VersionTools`), `[McpServerToolType]`, each tool a method of a few lines that maps input to a client call and the response to the tool result.
- `Hfs/`: `HfsClient` hand-written (three calls, FHIR has no OpenAPI document here) and `HfsTools`.
- `Identity/`: reads `X-Organization-Id`, `X-User-Id`, `X-User-Role` and `X-Correlation-Id` from the MCP HTTP request and puts them on every outgoing call unchanged; HFS receives the Organization as `X-Tenant-ID`. Absent headers are absent; nothing is invented; no permission logic. A Titration call that fails for a missing header surfaces as the tool's error text, which names the header.
- Tool naming: `titration_<action>` and `hfs_<action>` in snake case, the action named as the handler of ADR 0005; `ping` is removed.
- Tool results: JSON text `{ "line": "<one sentence for the Conversation>", "data": { ... }, "sources": [ ... ]? , "link": { "path", "label" }? }`; `sources` only on tools that read clinical data (runs with results, `hfs_run_sql`), with the run id or query, "de-identified data" and the data-as-of when known. Errors are MCP tool errors with a plain sentence. Every tool declares the MCP annotation `readOnlyHint` (true for reads) and `title` (a short label such as "Titration: list folders").
- Configuration: `Titration__BaseUrl` (fallback `services__titration__http__0`), `Hfs__BaseUrl` (fallback `services__hfs__http__0`), timeouts; the service starts without either and reports them in `GET /health` as `"titration":"configured"|"missing"`, `"hfs":"configured"|"missing"`.
- Logs: one structured line per tool call with `tool`, `organization`, `user`, `correlation`, `durationMs`, `ok`; never the result rows or SQL text.
- This ticket ships the foundation with two tools so it is verifiable: `titration_list_folders` and `hfs_list_view_definitions` (their full behaviour is specified in tickets 02 and 04 and is implemented here for these two).
- README rewritten: layout, naming, result shape, identity rule, how to regenerate the client, how to list tools with the MCP Inspector.

## Acceptance

1. Given the MCP running with both base URLs, when `tools/list` is read, then it lists `titration_list_folders` with `readOnlyHint: true` and title "Titration: list folders", `hfs_list_view_definitions` with `readOnlyHint: true`, and no `ping`.
2. Given `tools/call titration_list_folders` with `X-Organization-Id: northgate-health`, when it runs, then the result text is JSON with `line` and `data.folders` matching `GET /analyses/folders` of Titration.
3. Given `tools/call titration_list_folders` without `X-Organization-Id`, when it runs, then the tool errors with a sentence containing `X-Organization-Id`, and the log line has `ok: false` and an empty `organization`.
4. Given `GET /health` with `Hfs__BaseUrl` unset, when it is read, then `"hfs":"missing"` and the service is up.
5. Given `pnpm --filter @titration/mcp check`, when it runs, then the generated client is produced and the build is green with warnings as errors.

## Constraints

- The MCP calls Titration and HFS over HTTP only; no reference to `Titration.Application`, no database connection.
- The generated client is never committed; the generator runs in `build` and `check` (the `package.json` scripts) and reads `services/titration/openapi/titration.json`, built by `pnpm --filter @titration/titration build` first (Turborepo dependency declared).
- English, vocabulary of AGENTS.md rule 9 in every `line` and `title`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The remaining tools (tickets 02 to 04); the Assistant's connection (ticket 05); Aspire wiring (ticket 05); authentication (post-MVP).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (tool tests with a fake HTTP handler for Titration and HFS; an identity test).
- `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
