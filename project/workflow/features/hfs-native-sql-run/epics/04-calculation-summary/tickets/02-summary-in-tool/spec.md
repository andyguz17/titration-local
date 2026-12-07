# Ticket 02 · `titration_run_calculation` answers the summary

Feature: `hfs-native-sql-run` · Epic: `04-calculation-summary` · Size: S · Depends on: `04-calculation-summary/01-result-summary`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/brief.md`
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` point 6
- `services/mcp/Titration/PageAnalysisTools.cs`: `RowsShown` (line 30), the tool `titration_run_calculation` (line 172), its wait loop (around 190-226) and how it builds its result (line 205)
- `services/mcp/README.md`: "Tools", "Result shape", "The Titration client" (the client is generated from `services/titration/openapi/titration.json`)
- `services/mcp/Titration.Mcp.Tests/PageAnalysisToolTests.cs:26,260-295`

## Requirement

The result of the tool `titration_run_calculation`, when the calculation finished `ok`, carries the summary per column that titration answers with the result (ticket 01), next to the row count, the data as of and the rows it already answers. The rows stay at most 50.

The tool's description says, in one sentence, that the summary covers every row of the result while the rows shown are at most 50.

When titration answers no summary (a failed result, or a result stored without one), the tool answers as today, without the field.

## Acceptance

1. Given a calculation whose result has 500 rows with a number column from 0 to 499, the tool's result has 50 rows and a summary whose `max` for that column is 499.
2. The tool's description, as `tools/list` shows it, mentions the summary.
3. Given a failed calculation, the tool's result has no summary and names the reason as today.
4. The tool still answers `queued` or `running` when the calculation did not finish in its wait, without rows and without summary.

## Constraints

- The tool passes the summary on as titration answers it; it works nothing out and reads no further rows.
- The description stays one paragraph; it does not tell the Assistant when or how to use the summary.
- `services/mcp/README.md` ("Tools" or "Result shape") names the field.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Paging, a larger row limit, a new tool.
- Any other tool's result.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
