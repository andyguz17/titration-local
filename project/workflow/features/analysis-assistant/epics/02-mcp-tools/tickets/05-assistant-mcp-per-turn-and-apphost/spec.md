# Ticket 05 · The Assistant connects to the MCP per turn; Aspire wiring

Feature: `analysis-assistant` · Epic: `02-mcp-tools` · Size: M · Depends on: `01-agent-knowledge/03-deferred-tools-and-search`, `02-mcp-tools/02-titration-library-and-block-tools`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decisions 2, 8)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 14)
- `.agents/skills/backend/SKILL.md`, `.agents/skills/aspire-apphost/SKILL.md`
- `docs/decisions/0010-strands-harness-for-the-assistant.md`, `0016-product-first-assistant-deferral.md` (the opt-in graph), `0018-assistant-contract.md` (identity headers)
- `services/assistant/src/conversation/infrastructure/mcp-tool-source.ts` (probing, available or unavailable), `tool-source.ts`, `harness-agent-factory.ts`, `src/health/`, `src/config/app-config.ts` (`ASSISTANT_MCP_URL`, `ASSISTANT_MCP_PROBE_SECONDS`), the tool registry of epic 01 ticket 03
- `services/mcp/README.md` (identity headers, annotations)
- `apps/web/src/shell/AssistantWorking.tsx` (the "Consulting <label>…" line and where labels come from)
- `apphost/apphost.cs`, `apphost/README.md`, `services/assistant/README.md`

## Requirement

Service:
- The MCP tool source opens a connection per turn with the turn's identity headers (`X-Organization-Id`, `X-User-Id`, `X-User-Role`, `X-Correlation-Id`) on the HTTP transport, lists tools once per turn (cached for the turn), and closes at the end of the turn. The periodic probe keeps the `available` or `unavailable` status for `/health` and `/capabilities` without identity.
- MCP tools enter the registry of ticket 03 with `source: "mcp"`, `readOnly` from `readOnlyHint`, and a label from the `title` annotation; they are deferred for the orchestrator (its `discover` pattern `*` covers them) and fixed for any agent whose file names them.
- `tool.started` events carry `label` (the title) so the working line reads `Consulting Titration: list folders…`.
- The result JSON of an MCP tool is passed to the model as text; its `sources`, when present, feed the turn's `sources` event exactly as local tools do; its `line` and `link` are kept on the step (`steps[].line`, `steps[].link`) for epic 03 ticket 03 to render.
- `/health` reports `"mcp":"available"` with the tool count; `/capabilities` lists MCP tools with `source: "mcp"`.

Aspire:
- `mcp` references `titration` (injects `Titration__BaseUrl`) and `hfs` (injects `Hfs__BaseUrl`) and waits for `titration`; `assistant` gets `ASSISTANT_MCP_URL` from the `mcp` resource's `/mcp` endpoint (already referenced and awaited). The optional graph of ADR 0016 stays optional (`Assistant:Enabled`). README rows updated.

## Acceptance

1. Given the stack with the MCP, when a turn from Home asks "How many analyses are in the first folder? Use the tools.", then the stream has `tool.started` named `search_tools`, then `tool.started` named `titration_list_folders` or `titration_list_analyses` with `label` starting with `Titration:`, and the answer's count equals Titration's.
2. Given that turn, when the MCP log is read, then the tool call lines have `organization` `northgate-health` and `user` `andy` (the headers of the turn), and `correlation` equal to the turn's correlation id in the assistant log.
3. Given `GET /capabilities`, when it is read, then the MCP tools appear with `source: "mcp"` and `exposure: "deferred"`, and `GET /health` has `"mcp":"available"`.
4. Given the MCP stopped, when a turn runs, then it still answers (no MCP tools, `search_tools` finds nothing) and `/health` says `"mcp":"unavailable"` within the probe interval.
5. Given a turn that called `titration_get_view_sample_rows`, when `GET /conversations/:id` is read, then the step has `line` "Read 3 sample rows of <view>" and the turn's `sources` has `data: "de-identified"`.
6. Given `cd apphost && aspire run -- --Assistant:Enabled=true`, when the dashboard shows the resources, then `mcp` has `Titration__BaseUrl` and `Hfs__BaseUrl` set and `assistant` has `ASSISTANT_MCP_URL`; `pnpm --filter @titration/apphost check` is green.

## Constraints

- Identity never travels as a tool argument; the model cannot set the Organization.
- One MCP connection per turn, none kept open between turns; the probe is the only standing call.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Rendering of `line` and `link` in the dock (epic 03 ticket 03); client tools.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `pnpm --filter @titration/assistant test` and `pnpm --filter @titration/apphost check` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
