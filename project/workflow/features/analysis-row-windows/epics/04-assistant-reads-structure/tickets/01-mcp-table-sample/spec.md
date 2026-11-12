# Ticket 01 · The MCP tools hand over a sample of each table

Feature: `analysis-row-windows` · Epic: `04-assistant-reads-structure` · Size: M · Depends on: `03-tables-load-on-scroll/01-first-window-in-documents`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-row-windows/brief.md` (decision 3)
- `services/mcp/README.md`
- `services/mcp/Titration/RunTools.cs` (`titration_get_run`, `titration_try_block`), `LibraryTools.cs` (`titration_get_analysis`, `includeResults`), `AnalysisReading.cs`, `services/mcp/Results/ToolResult.cs`
- `services/mcp/Titration.Mcp.csproj` (the client is generated from `services/titration/openapi/titration.json`)
- `services/mcp/Titration.Mcp.Tests/TitrationToolTests.cs` (lines 158 to 184), `RunsViewsVersionsToolTests.cs`
- For the wording the model already knows: `apps/web/src/pages/analyses/analysis-run-tools.ts` (the descriptions at lines 143 and 173, `SAMPLE_MAX_ROWS = 30`)

## Requirement

Wherever an MCP tool hands the model a stored table (`titration_get_run` with results, `titration_get_analysis` with `includeResults` true), the table carries:

- its `columns`, `totalRows`, `storedRows`, `truncated` and `totalRowsKnown` as the service gives them, and
- `rows` cut to a sample of at most 30 rows (the first rows), with `sampled: true` when the table holds more rows than the sample and `sampled: false` otherwise.

The sample size is a typed option of the MCP service, default 30, valid 1 to 200, validated at start and documented in `services/mcp/README.md`.

The tool descriptions and the `includeResults` parameter descriptions say, in plain words, that a table comes as its columns, its counts and a sample of its first rows, that a sample is not the whole result, and that `truncated` means the block produced more rows than the table keeps. Chart and measures outputs, the summary without results (`rows` as the sum of `totalRows`), `titration_try_block` and every other tool are unchanged.

## Acceptance

1. Given a run whose table holds 500 rows in the service's answer and `storedRows` 5000, `titration_get_run` hands over that table with 30 rows, `sampled` true, `storedRows` 5000 and `totalRows` 5000 (test).
2. `titration_get_analysis` with `includeResults` true hands over the same table with 30 rows and `sampled` true (test).
3. A table of 2 rows comes with its 2 rows and `sampled` false (the existing test at `TitrationToolTests.cs:175` adapted).
4. A cut query table comes with `truncated` true and `totalRowsKnown` false (test).
5. `titration_get_analysis` with `includeResults` false answers exactly as before (the existing summary test passes unchanged).
6. The descriptions of `titration_get_run` and of `includeResults` contain the words "sample" and "first rows".
7. Starting the MCP service with the sample option set to 0 fails at start with a message that names the option and its range (test).

## Constraints

- The MCP service reads Titration only through its generated client; no new call to the rows route.
- No cell values in logs; `ToolResult.Rows` stays a log-only count.
- Vocabulary: Assistant, Conversation (rule 9); descriptions in plain words.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A tool that reads further windows (the person decided against it).
- The page's client tools (ticket 02 of this epic).
- `services/assistant`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass. The names of the tests for acceptance 1, 2 and 4 contain "Sample".
- `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green (or the workspace's equivalents named in its README).
- `services/mcp/README.md` lists the option and says what a table looks like to the model.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
