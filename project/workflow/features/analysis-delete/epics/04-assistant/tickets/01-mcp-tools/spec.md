# Ticket 01 · MCP tools to preview and delete an analysis

Feature: `analysis-delete` · Epic: `04-assistant` · Size: M · Depends on: `02-service/02-delete-analysis`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-delete/brief.md` (the technical decisions: the contract of `PreviewDeleteAnalysis` and `DeleteAnalysis`)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md` (the MCP tools paragraph)
- `services/mcp/README.md` (Run and test, the tools table)
- `services/mcp/Titration/LibraryTools.cs` (where the two tools go), `VersionTools.cs` (`titration_deprecate_analysis` as the model), `BlockTools.cs` (`titration_delete_block`), `TitrationClient.cs`, `services/mcp/Results/`
- `services/mcp/Titration.Mcp.csproj` (the client is generated from `services/titration/openapi/titration.json`: build the titration service first)
- Tests: `services/mcp/Titration.Mcp.Tests/TitrationToolTests.cs` (the exact sorted set of library and block tools), `RunsViewsVersionsToolTests.cs`, `ToolTests.cs` (titles and read-only hints)

## Requirement

Two tools in the library tools of the Titration MCP server, with no logic of their own: each calls one operation of the titration service and reports what it answered.

- `titration_preview_delete_analysis` (title "Titration: preview deleting an analysis", read-only): takes the analysis id; calls `PreviewDeleteAnalysis`; the result says in one line whether the analysis can be deleted and what goes with it, and carries the service's answer as data. Lines: "<title> can be deleted: <n> versions, <n> runs and <n> documents go with it." / "<title> cannot be deleted: it is published. Deprecate it first." / "<title> cannot be deleted now: a run is in progress."
- `titration_delete_analysis` (title "Titration: delete analysis", not read-only): takes the analysis id; reads the title, calls `DeleteAnalysis`; the result line is "Deleted <title>". A refusal of the service comes back as a tool error carrying the service's sentence, as the other tools do.

Each `[Description]` is one a model can act on: what the tool does, that deletion is for good and takes versions, runs and documents with it, that it is the same as Delete in the library row menu, that a published analysis is deprecated first, and (for the delete tool) that it needs a confirmed Plan.

## Acceptance

1. The server lists both tools with their titles; the preview tool carries the read-only hint and the delete tool does not.
2. `titration_preview_delete_analysis` on a deletable analysis answers the "can be deleted" line with the three numbers; on a published one the "it is published" line.
3. `titration_delete_analysis` answers "Deleted <title>" and the service received `DELETE /analyses/{id}` with the caller's Organization and person headers.
4. When the service answers 409, the tool result is an error that contains the service's sentence ("Deprecate it first." or "A run is in progress. Try again when it finishes."); for 404, the service's not-found sentence.
5. The tools table of `services/mcp/README.md` lists both.

## Constraints

- One static class per module with `[McpServerToolType]`; no rule about what may be deleted lives in the MCP server.
- Tool names are exactly `titration_preview_delete_analysis` and `titration_delete_analysis` (the web and the Assistant's instructions name them).
- Tool calls stay logged as today (`Tool call tool=… ok=…`); no title, no PHI.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Assistant's instructions (ticket 02).
- Any change in `services/assistant` code: tools are discovered.

## Definition of done

- Tests for the two tools pass; the tests that assert the tool sets and hints are updated and pass; the existing ones still pass.
- `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
