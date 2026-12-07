# Ticket 01 · The tools of a page analysis

Feature: `analysis-artifact` · Epic: `04-assistant-authoring` · Size: M · Depends on: `02-analysis-model/03-write-page`, `03-calculation-runs/02-reads-refresh-and-limits`

## Read first

- `docs/modules/02-analysis/analysis-artifact/brief.md` (the feature)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (the contracts of this ticket come from it)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`
- `services/mcp/README.md`, `services/mcp/Titration/` (`LibraryTools.cs`, `BlockTools.cs`, `RunTools.cs`, `VersionTools.cs`, `AnalysisReading.cs`), `services/mcp/Results/` (`ToolResult`, `ToolLink`)
- `services/mcp/Titration.Mcp.Tests/` (`McpHost.cs`; `TitrationToolTests.cs`, `RunsViewsVersionsToolTests.cs` and `ToolTests.cs` assert the lists of tools)
- `services/assistant/src/conversation/tools/README.md` and `infrastructure/item-sources.ts`

## Requirement

The tool gateway gains one class of tools for page analyses, each a thin call to a titration use case:

| Tool | Does | Read-only |
|---|---|---|
| `titration_create_page_analysis` | Creates a page analysis for a conversation: `title`, `conversationId`, `origin` | no |
| `titration_get_page_analysis` | Its page, its calculations and its revision | yes |
| `titration_write_calculation` | Writes a calculation; a refusal returns the problems | no |
| `titration_delete_calculation` | Removes one | no |
| `titration_write_page` | Writes the page; a refusal returns the problems | no |
| `titration_run_calculation` | Asks for a calculation with parameter values, waits up to 60 seconds, and returns its status, reason, row count, data date and at most 50 rows; `refresh` optional | yes |

Every tool that creates or changes an analysis returns a link to it in its conversation, `/conversations/{conversationId}?analysis={id}`, labelled with the analysis' title. A refusal of the write door is a tool result the model can act on (the problems with their lines), not a tool failure. The data label of these tools' sources is the one the gateway already uses.

The tools that create or change the workbook leave the gateway with their tests: every tool of `BlockTools`, `RunTools` and `VersionTools`, and from `LibraryTools` the three `titration_create_analysis*`, `titration_update_analysis`, `titration_move_analysis`, `titration_create_folder`, `titration_list_folders`, `titration_preview_delete_analysis` and `titration_delete_analysis`. `titration_list_analyses` and `titration_get_analysis` stay.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the stack, when `GET /capabilities` of the Assistant is read, then it lists the six tools above, with `titration_get_page_analysis` and `titration_run_calculation` read-only and the other four not.
2. It lists no tool whose name contains `block`, and none of `titration_run_analysis`, `titration_re_run`, `titration_save_version`, `titration_publish_version`, `titration_create_analysis`, `titration_create_analysis_from_template`, `titration_create_analysis_from_data`.
3. Given a write of a page with a `while`, when the tool is called, then its result holds the problem's message and line, and the call is reported as finished, not failed.
4. Given `titration_create_page_analysis` with a conversation id, then its result carries the link `/conversations/<that id>?analysis=<the new id>`.
5. Given `titration_run_calculation` on a calculation with 500 rows, then the result holds 50 rows and says there are 500.

## Constraints

- One static tool class per module; each tool has a description a model can act on and no logic beyond the call (`backend` skill).
- The generated client comes from the regenerated OpenAPI document; nothing is written by hand over it.
- Tests that assert the list of tools are changed in the same change (AGENTS.md rule 20); no compatibility path for a removed tool.
- Tool names keep the `titration_<action>` form (ADR 0020).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Assistant's prompts, skills and agents (`02-authoring-skill`).
- The report tools: `report-artifact` adapts them.
- Removing the workbook's endpoints in titration (pending row 252).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
