# Ticket 02 · Tool titration_list_attention

Feature: `home-assistant-actions` · Epic: `01-home-tools` · Size: M · Depends on: none

## Read first

- `docs/modules/01-home/home-assistant-actions/brief.md` (feature brief) read with `/home/andres/Helios/titration/.claude/workflow/features/home-assistant-actions/brief.md` (decisions that replace its stale parts)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0020-*` (decision 5: `services/mcp` is a thin gateway, tools named `titration_<action>`, identity headers forwarded as received), `docs/decisions/0018-*` (the `sources` event)
- `services/mcp/README.md`, `services/mcp/Titration/RunTools.cs` and `LibraryTools.cs` (pattern: `[McpServerTool]`, `ToolRun.Execute`, `ToolResult(Line, Data, Sources, Link)`), `services/mcp/Results/ToolResult.cs`
- `services/mcp/Titration.Mcp.Tests/` (`McpHost.cs`, `FakeUpstream`), the NSwag client `ITitrationClient` generated from `services/titration/openapi/titration.json` (`GET /home/attention`, `GET /home/sources`)

## Requirement

Use case `list_attention`. A read-only MCP tool `titration_list_attention`, with no parameters, returns the rows of Needs you exactly as `GET /home/attention` gives them, in the same order: per row its id, kind label, title, context text, time, action label and the path the action opens. The result line says how many items need attention, or that nothing does. The result carries its origin so the turn emits the `sources` event with the data as of time: the last data time of `GET /home/sources`. If the sources answer cannot be read the rows are still returned, without the data as of time. If the attention answer cannot be read the tool reports the failure the way the other tools do.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `GET /capabilities` of the Assistant lists `titration_list_attention` as read-only.
2. With rows upstream, the tool result has the same row titles in the same order as `GET /home/attention`.
3. With no rows upstream, the result line says nothing needs attention and the data is an empty list.
4. The result carries the data as of time equal to the last data time of `GET /home/sources`; with sources failing, rows come back and no time is carried.
5. In a Conversation, an answer built on this tool is followed by the "data as of" line.

## Constraints

- No `role` parameter and no filtering: there is no identity yet (briefing decision 1).
- No permission logic in `services/mcp`; headers are forwarded by the existing handler.
- The tool description states what it returns in plain words; it does not instruct the Assistant when to navigate or what to say.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Plan, source (never feed), Organization.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Tools for Pick up where you left off or Coming up.
- Dismissing an item.
- Changing `services/titration`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
