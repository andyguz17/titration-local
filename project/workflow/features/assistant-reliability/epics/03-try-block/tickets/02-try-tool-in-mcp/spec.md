# Ticket 02 · Try tool in the MCP

Feature: `assistant-reliability` · Epic: `03-try-block` · Size: S · Depends on: `03-try-block/01-try-endpoint`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 13, 15)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md` (the MCP is a thin gateway)
- `services/mcp/README.md`, sections "Tools" and "Result shape"
- `services/mcp/Titration/RunTools.cs` (`titration_run_block`, how a tool calls Titration and shapes its result), `TitrationClient.cs`, `Results/ToolResult.cs`
- `services/mcp/Titration.Mcp.Tests/RunsViewsVersionsToolTests.cs`, `McpHost.cs`

## Requirement

A tool `titration_try_block` with `analysisId`, `type`, `code` and optional `afterBlockId` calls `POST /analyses/{id}/blocks/try` and answers the endpoint's body in the MCP's result shape. Its description says, in the product's words, that it executes one block the way a run would, against the latest run's outputs, answers the result or the failure with its reason, and records nothing: no run, nothing on the page, nothing the person sees; that it is for testing code before it is written to the page; and that a chart or a compute with inputs needs a finished run first. A 409 `no_run_yet`, a 400 and a 404 become tool failures with the endpoint's code and message, as the other tools do. The README lists the tool in the Runs group.

## Acceptance

1. Given a Titration that answers the try with `ok`, when `titration_try_block` is called with a query, then the tool result carries `status` `ok` and the outputs.
2. Given a try that answers `failed` with a reason, then the tool result carries `status` `failed` and the reason.
3. Given 409 `no_run_yet`, then the tool fails with that code and message.
4. Given a missing `type`, then the tool fails before calling Titration, naming the field.
5. Given `pnpm --filter @titration/mcp test`, then tests cover 1 to 4 and the suite is green; the README names `titration_try_block`.

## Constraints

- Thin gateway: no logic beyond the call and the result shape.
- The tool name follows the `titration_<verb>_<noun>` pattern; vocabulary "try", never "dry run".

## Out of scope

- The block author's use of it (ticket 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
