# Ticket 03 · Tools that read the shape of the data

Feature: `views-made-by-the-assistant` · Epic: `01-data-shape` · Size: S · Depends on: `01-data-shape/02-resource-shape`

## Read first

- `AGENTS.md` (rules 2, 9, 11, 12, 13, 20)
- `docs/decisions/0037-views-made-by-the-assistant.md` (the decision this feature builds)
- `.agents/skills/backend/SKILL.md` (an MCP tool is one static class per module with a `[Description]` and no logic)
- `services/mcp/Titration/ViewTools.cs` (the pattern to copy)
- `services/mcp/Titration.Mcp.csproj` (the client is generated from `services/titration/openapi/titration.json`: build titration first)
- `services/mcp/Titration.Mcp.Tests/ToolTests.cs` and `ViewToolTests.cs`

## Requirement

Two read-only tools in `services/mcp`, thin calls to titration: `titration_get_data_shape` (no argument) and `titration_get_resource_shape` (`resourceType`). Their descriptions say, in plain words for the model, what each answers, that no resource is returned, and that the first one tells data without views from no data.

## Acceptance

1. `tools/list` of the mcp service includes both names, each marked read-only, each with a title and a description.
2. Calling `titration_get_data_shape` for an Organization returns what `GET /analyses/data/shape` answers; calling `titration_get_resource_shape` with `Observation` returns what `GET /analyses/data/shape/Observation` answers.
3. A type without data comes back as a result that says the resource type holds no data, not as a thrown error.
4. The tests that pin tool names, titles and `ReadOnly` include the two tools.

## Constraints

- No logic in the tool: it calls the generated client inside the existing `run.Execute` wrapper.
- Vocabulary: Organization, view, never tenant or mapping.
- The `hfs_*` tools stay as they are.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Guidance for the Assistant (epic 03).
- README rows (ticket `03-end-to-end/03-readmes`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with the Organization id and the ids of the flow; no protected health information, no value read from a resource, no secrets.
- Nothing committed; the report lists the files touched.
