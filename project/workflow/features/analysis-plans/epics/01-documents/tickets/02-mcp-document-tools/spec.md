# Ticket 02 · MCP document tools

Feature: `analysis-plans` · Epic: `01-documents` · Size: S · Depends on: `01-documents/01-titration-documents-store`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-plans/brief.md` (decision 3)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/mcp/README.md`, `services/mcp/Titration/LibraryTools.cs` (tool shape, `ToolRun`, result `{line, data, sources?, link?}`), `services/mcp/Titration/TitrationClient.cs`, `services/mcp/Titration.Mcp.Tests/TitrationToolTests.cs`
- `services/titration/README.md` (the documents endpoints of ticket 01)

## Requirement

Two read-only MCP tools expose documents to the Assistant, delegating to the regenerated titration client:

- `titration_list_documents` (`ReadOnly = true`), input `{ analysisId }`: the documents linked to that analysis. `line`: "N documents" (or "No documents"); `data`: the items with `id`, `name`, `mediaType`, `sizeBytes`, `createdAt`.
- `titration_get_document` (`ReadOnly = true`), input `{ documentId }`: `line`: "<name> · <mediaType> · <size in KB or MB>"; `data`: the metadata. A 404 from titration becomes the tool's failure line "Document not found".
- Identity headers are forwarded as received, like every other tool.
- The README's tools table lists both, and the table is brought current with the run, view and version tools it omits today.

## Acceptance

1. Given the MCP running against titration, when the Assistant's `GET /capabilities` is read, then the deferred tools include `titration_list_documents` and `titration_get_document`.
2. Given a document linked to `pending-by-weekday`, when the Assistant is asked "Use titration_list_documents on analysis pending-by-weekday and tell me the names", then the stream has `tool.started` for `titration_list_documents` and the answer contains the document name.
3. Given that document's id, when the Assistant is asked "Use titration_get_document on <id> and tell me its media type", then the answer contains `text/markdown`.
4. Given an unknown id, when `titration_get_document` runs, then the Assistant reports the document was not found (the answer contains "not found").

## Constraints

- Tools are read-only; no document bytes pass through the MCP (the reader subagent fetches content directly, ticket 03).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Upload or link through the MCP (the web uploads; the Assistant links at approval through the create flow of epic 03).

## Definition of done

- Tests for the new behaviour pass (`Titration.Mcp.Tests`) and the existing ones still pass.
- `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
