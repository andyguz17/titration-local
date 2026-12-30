# Ticket 03 · The Assistant lists the Library

Feature: `library-page` · Epic: `02-library-list` · Size: S · Depends on: `02-library-list/02-search-and-paging`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 12)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/library-page/brief.md` (decision 13, Out)
- `services/mcp/README.md`, `services/mcp/Titration/PageAnalysisVersionTools.cs`, `services/mcp/Titration/LibraryTools.cs` (the old folder tools: not to be changed), `services/mcp/Titration.Mcp.Tests/`
- Where the Assistant's tool list is documented or allowed: `services/assistant/README.md`, `services/assistant/.agent/agents/assistant.md`

## Requirement

MCP tool `titration_list_library` in `services/mcp`: reads `GET /library` of titration for the caller's Organization.

- Arguments: `search` (optional text, passed as `q`), `cursor` (optional), `limit` (optional, default 50).
- Answer: per item the id, kind, title, where it came from (the Assistant, or the playbook's name), version, data date, owner and when it was updated; the counts; and the next cursor when there is one.
- Its description says in one or two sentences what the Library is (what the Organization saved) and that an item's id opens with the existing page-analysis tools. It does not tell the Assistant when or how to answer.
- The tool is available to the Assistant wherever the page-analysis tools are (the same registration and allow-list), and listed in `services/mcp/README.md`.

## Acceptance

1. The tool appears in the MCP server's tool list under the name `titration_list_library`.
2. Called with no arguments it returns the saved analyses of the Organization, newest update first; with `search` only the matches.
3. A titration error is returned as the other tools return it (stable code, plain message).
4. `titration_list_analyses` and `titration_get_analysis` behave as before.

## Constraints

- Vocabulary: Library, Organization, Assistant. No instruction to the model about how to behave per scenario.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Retiring or renaming the folder tools (issue #486). Prompt or skill changes beyond registering the tool.

## Definition of done

- Tests for the tool pass (`dotnet test` of `Titration.Mcp.Tests`) and the existing ones still pass; the assistant workspace's tests still pass if its tool list changed.
- No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
