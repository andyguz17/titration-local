# Ticket 03 · Tool titration_describe_sources

Feature: `home-assistant-actions` · Epic: `01-home-tools` · Size: S · Depends on: `01-home-tools/01-late-sources-in-describe-sources`

## Read first

- `docs/modules/01-home/home-assistant-actions/brief.md` (feature brief) read with `/home/andres/Helios/titration/.claude/workflow/features/home-assistant-actions/brief.md` (decisions that replace its stale parts)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0020-*` (decision 5), `docs/decisions/0018-*` (the `sources` event)
- `services/mcp/Titration/` (the tool added by `01-home-tools/02-mcp-list-attention` is the closest pattern), `services/mcp/Results/ToolResult.cs`, `services/mcp/Titration.Mcp.Tests/`
- `services/titration/openapi/titration.json`, `GET /home/sources` with `lateSources`

## Requirement

Use case `describe_sources`. A read-only MCP tool `titration_describe_sources`, with no parameters, returns what `GET /home/sources` answers: the last data time, how many sources are receiving, and the names of the late sources. The result line states those three facts in one sentence; the link points to the Sources page of the web (`/sources`); the result carries the data as of time so the turn emits the `sources` event.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `GET /capabilities` of the Assistant lists `titration_describe_sources` as read-only.
2. The result data has the last data time, the receiving count and the late source names of `GET /home/sources`.
3. The result has a link to the Sources page and carries the data as of time.
4. When `GET /home/sources` fails, the tool reports the failure the way the other tools do; it returns no invented time.
5. In a Conversation, an answer built on this tool is followed by the "data as of" line.

## Constraints

- Never per-source completeness or percentages.
- The word is source, never feed, in the name, description and line.
- No permission logic in `services/mcp`.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Plan, source (never feed), Organization.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Reading HIE directly from `services/mcp`.
- Changing the page.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
