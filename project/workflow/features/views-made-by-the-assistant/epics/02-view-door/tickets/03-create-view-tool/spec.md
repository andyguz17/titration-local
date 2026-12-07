# Ticket 03 · The tool that saves a view

Feature: `views-made-by-the-assistant` · Epic: `02-view-door` · Size: S · Depends on: `02-view-door/02-usable-at-once`

## Read first

- `AGENTS.md` (rules 2, 9, 11, 12, 13, 20)
- `docs/decisions/0037-views-made-by-the-assistant.md` (the decision this feature builds)
- `.agents/skills/backend/SKILL.md`
- `services/mcp/Titration/PageAnalysisTools.cs` (a write tool: `ReadOnly = false`, a refusal with problems is returned as a result)
- `services/mcp/Titration/TitrationClient.cs` (adds `Idempotency-Key`)
- `services/mcp/Titration.Mcp.Tests/ToolTests.cs`, `PageAnalysisToolTests.cs`

## Requirement

One tool in `services/mcp`, `titration_create_view`, a thin call to `CreateView`. Its argument is the ViewDefinition. Its description tells the model: it saves a view for the whole Organization; a view is about the structure of the data, never about one question; every column needs a description; look for an existing view first.

## Acceptance

1. `tools/list` includes `titration_create_view`, not read-only, with a title and a description.
2. Calling it with a valid definition saves the view (it is then in `GET /analyses/views`) and returns the view.
3. A refusal (`name-taken`, `no-data`, `invalid-definition`, `not-answerable`) comes back as a result with the problems, not as a thrown error.
4. The tests that pin tool names, titles and `ReadOnly` include it.

## Constraints

- No logic in the tool and no call to HFS from `services/mcp`.
- The `hfs_*` tools stay read-only.
- Vocabulary: Organization, view.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A tool to update or delete a view.
- Guidance files of the Assistant (epic 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with the Organization id and the ids of the flow; no protected health information, no value read from a resource, no secrets.
- Nothing committed; the report lists the files touched.
