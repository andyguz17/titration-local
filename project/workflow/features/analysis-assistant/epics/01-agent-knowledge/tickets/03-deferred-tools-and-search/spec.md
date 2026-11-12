# Ticket 03 · Deferred tools and search

Feature: `analysis-assistant` · Epic: `01-agent-knowledge` · Size: M · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decision 8)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0010-strands-harness-for-the-assistant.md`
- `services/assistant/src/conversation/tools/index.ts` and `README.md` (the local registry and its convention), `src/conversation/tool-source.ts` (`ToolSource`, `TOOL_SOURCES`), `src/conversation/infrastructure/mcp-tool-source.ts`, `harness-agent-factory.ts` (`[...LOCAL_TOOLS, ...mcp.tools()]`), `strands-assistant-harness.ts`, `src/capabilities/`
- `services/assistant/README.md`, "Capabilities"

## Requirement

The model does not carry every tool definition. The registry classifies the tools of all sources into a fixed set and a deferred set per turn, and the model finds deferred tools by searching.

- Every tool of every source carries metadata `{ name, description, source: "local" | "mcp" | "client", readOnly: boolean }`.
- The turn's agent configuration (ticket 04 reads it from a file; until then the orchestrator's defaults are: `tools: ["search_tools", "confirm_plan", "delegate_*"]`, `discover: ["*"]`) names two pattern lists: `tools` (always in the model call) and `discover` (searchable). Patterns are tool names with `*` as a suffix wildcard. A tool matched by neither is invisible to that agent.
- `search_tools({ query: string })` is a local tool. It matches the query's words, case-insensitive, against names and descriptions of the agent's discoverable tools, returns up to 10 `{ name, description }` ordered by number of words matched, and adds them to the turn's active set: from the next model call of that turn they are called like any tool. The result text ends with "These tools are now available." when any was found, or "No tool matches." when none.
- Each model call logs `assistant.model` with `toolCount` and `tools` (the names in the call), and the turn's first call includes only the fixed set.
- `GET /capabilities` lists `tools: [{ name, source, readOnly, exposure: "fixed" | "deferred" }]` for the orchestrator's configuration.

## Acceptance

1. Given the service with no MCP, when a turn asks "Which tools do you have about versions? Search before answering.", then the stream has `tool.started` named `search_tools`, its `tool.finished` result contains "No tool matches.", and the answer says no tool was found.
2. Given a fake tool source in a unit test with tools `alpha_list_things` ("List the things") and `beta_count` ("Count beta"), and discover `["alpha_*"]`, when `search_tools({ query: "list things" })` runs, then it returns only `alpha_list_things` and the next model call includes `alpha_list_things` and not `beta_count`.
3. Given the first model call of any turn, when the `assistant.model` log line is read, then `tools` contains `search_tools` and no deferred tool.
4. Given `GET /capabilities`, when it is read, then `tools` has `search_tools` with `exposure: "fixed"`.

## Constraints

- Search is text matching in the service; no embeddings, no external index.
- The active set lives with the turn, never across turns; a found tool is searched again in the next turn (the orchestrator keeps the result in its answer text when it needs it).
- The `tools/README.md` convention is updated with the metadata and the two lists.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Agent files (ticket 04); the MCP connection per turn (epic 02 ticket 05); client tools (epic 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
