# Ticket 02 · Data profile tool in the MCP

Feature: `assistant-reliability` · Epic: `04-data-profile-before-plan` · Size: S · Depends on: `04-data-profile-before-plan/01-data-profile-endpoint`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 13, 15)
- `.agents/skills/backend/SKILL.md`
- `services/mcp/README.md`, sections "Tools" and "Result shape"
- `services/mcp/Titration/ViewTools.cs` (`titration_list_views`, `titration_get_view_profile`), `TitrationClient.cs`
- `services/mcp/Titration.Mcp.Tests/RunsViewsVersionsToolTests.cs`

## Requirement

A tool `titration_get_data_profile` with no input calls `GET /analyses/views/profile` and answers its body in the MCP's result shape. Its description says, in the product's words, that it describes every view the Organization has in one call: columns with type, meaning, how filled they are, distinct values and the most common one, the period column and its range, rows and data as of; that it is the first thing to read before planning an analysis, so a Plan only promises what the data holds; and that a column with filled percent 0 holds nothing. A 503 becomes the tool failure `hfs_unavailable` with the message, as the views tools do. The README lists it in the Views group.

## Acceptance

1. Given a Titration that answers the profile, when the tool is called, then the result carries the items.
2. Given 503 `hfs_unavailable`, then the tool fails with that code.
3. Given `pnpm --filter @titration/mcp test`, then tests cover 1 and 2 and the suite is green; the README names the tool.

## Constraints

- Thin gateway: no logic beyond the call and the result shape.
- Tool name pattern `titration_<verb>_<noun>`.

## Out of scope

- The Assistant's use of it (ticket 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
