# Ticket 01 · The view tools hand over the availability

Feature: `hfs-upgrade-and-view-failures` · Epic: `04-assistant-view-not-available` · Size: S · Depends on: `02-views-survive-a-broken-view/01-list-views-availability`, `02-views-survive-a-broken-view/02-data-profile-availability`

## Read first

- `AGENTS.md` (rules 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-upgrade-and-view-failures/brief.md` (decision 5, "Decided by the analyst")
- `services/mcp/Titration/ViewTools.cs` (`titration_list_views`, `titration_get_data_profile`, `titration_get_view_sample_rows`, `titration_get_view_profile`; line 51 reads a view's `DataAsOf`)
- The client generated from `services/titration/openapi/titration.json` (NSwag, `services/mcp/*.csproj` lines 27-37)
- `services/mcp/Results/ToolFailure.cs`
- Test: `services/mcp/Titration.Mcp.Tests/RunsViewsVersionsToolTests.cs` (fixture at 28-29, views at 225)

## Requirement

The MCP service compiles against the titration contract of epic 02 (`View.available`, nullable `View.rowCount`) and its view tools hand the state to the model unchanged:

- `titration_list_views` returns each view with `available`; a view that is not available has `available: false` and no row count.
- `titration_get_data_profile` returns the `problem` of a view that could not be profiled, as today.

The tool descriptions say what the state means, so the model can act on it without the Assistant's instructions:

- `titration_list_views`: add the sentence `A view with available false cannot be read right now: it has no row count, and no tool can read its rows.`
- `titration_get_data_profile`: add the sentence `A view with a problem could not be profiled: its rows and column numbers are not facts.`

`titration_get_view_sample_rows` and `titration_get_view_profile` keep answering a tool failure for a view that cannot be read.

## Acceptance

1. With one view not available, `titration_list_views` answers every view; that one carries `available: false` and a null or absent row count; the others carry `available: true` and their counts.
2. With one view unprofiled, `titration_get_data_profile` answers every view; that one carries its `problem`.
3. The two tool descriptions hold the two sentences above, exactly.
4. The service builds with warnings as errors against the regenerated client.

## Constraints

- No hand-written copy of the `View` type: the generated client is the contract.
- The tools add no field of their own and drop none.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Assistant's instructions (ticket 02).
- New tools, or filtering views out of a tool's answer.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green (use the workspace name its `package.json` declares).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
