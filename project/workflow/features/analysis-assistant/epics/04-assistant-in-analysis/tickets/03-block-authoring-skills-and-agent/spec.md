# Ticket 03 · Block authoring skills and the block-author agent

Feature: `analysis-assistant` · Epic: `04-assistant-in-analysis` · Size: M · Depends on: `01-agent-knowledge/05-knowledge-content`, `02-mcp-tools/05-assistant-mcp-per-turn-and-apphost`, `04-assistant-in-analysis/02-analysis-client-tools`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decisions 4, 5, 6, 7, 8)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `docs/decisions/0019-analysis-runs-execution.md`, `services/titration/Titration.Infrastructure/Analyses/README.md` (the runtime: SQL dialect, `output()`, how a compute block sees earlier results, the chart spec), `services/titration/Titration.Application/Analyses/Runs/Execution/` (one executor per block type: what each accepts)
- `packages/ui/src/charts.ts` and the `ChartSpec` type (the exact chart spec shape)
- `docs/design/modules/02-analysis/brief.md` ("Walkthrough and why" points 2, 8, 10; block types)
- `services/assistant/.agent/` as left by epic 01 (the orchestrator, `tool-choice`, the page guides); `services/mcp/README.md` (tool names)
- `docs/modules/02-analysis/analysis-workbook/brief.md` (what a block is, the clinical draft)

## Requirement

Four skills and one agent, as files, so the Assistant writes correct blocks and the orchestrator keeps its context small.

Skills:
- `analysis-sql`: the views of the Organization are tables (names from `titration_list_views` for the analysis, columns from `hfs_get_view_definition` or `titration_get_view_sample_rows`); the dialect HFS runs (SQLite today), one SELECT, no DDL; how to look at three sample rows before writing; always test the query with `hfs_run_sql` with `limit: 5` before returning it; the result shape the Editor shows; common mistakes (quoting, dates, joins across views).
- `analysis-compute`: the Python block as the runtime README describes it: how earlier blocks' results are reached, pandas, `output()` with a DataFrame (table), a dict (measures), a number (one measure), a chart spec (chart); size limits; no network, no files.
- `analysis-chart`: the chart spec fields and the kinds the Editor draws, with one example each; which block types feed a chart.
- `analysis-commentary`: a commentary is clinical text; the Assistant writes it in plain words, cites the run it read, never asserts what the data does not show; it always lands as a clinical draft that a reviewer approves (`titration_add_block` does that for commentary); length guidance.

Agent `block-author.md`: `model: claude-sonnet-5-5`; `skills: [analysis-sql, analysis-compute, analysis-chart, analysis-commentary, tool-choice]`; `tools: [read_analysis, titration_list_views, titration_get_view_sample_rows, titration_get_view_profile, hfs_list_view_definitions, hfs_get_view_definition, hfs_run_sql]`; `discover: []`. Body: it receives a task ("write a sql block for the pending rate by week in analysis X", or "fix block 3 of X whose error is …"), reads the analysis, finds views and columns, writes the code, tests SQL with `hfs_run_sql`, and returns only: the block type, a short title, the code in a fenced block, and one sentence of what it shows. It never writes into the page and never adds a block: the orchestrator does.

Orchestrator (`assistant.md` body, amended): the block flow. New block: plan, `confirm_plan`, `titration_add_block` (type, title, after block, no code), `delegate_block-author`, `set_block_code` on the new block, `run_block` when the person asked to see the result or the plan says so, report. Existing block: plan, `confirm_plan`, `delegate_block-author` with the current code, `set_block_code`, `run_block` when asked, report. Code in the Editor stays unsaved until the person asks to save.

## Acceptance

1. Given the Editor on `pending-by-weekday` and the request "Add a SQL block after block 1 that counts rows per weekday" accepted, when the turn ends, then the steps are, in order, `confirm_plan`, `titration_add_block`, `delegate_block-author` (with nested `hfs_run_sql` steps carrying `agent: "block-author"`), `set_block_code`; a new block row shows "Unsaved changes" and valid SQL; the lines read "Added block 2 · <title>" and "Wrote block 2 · unsaved".
2. Given "Run it and tell me what it shows" after that, when the turn ends, then `run_block` ran, the row shows rows, and the answer ends with the sources line from the run.
3. Given "Change block 1 so it groups by week" accepted, when the turn ends, then no block was added, block 1 shows "Unsaved changes" with new code, and the steps have no `titration_add_block`.
4. Given "Add a chart of block 2" accepted, when the turn ends, then a chart block exists with a spec the Editor draws after `run_block` (the row shows a chart, no error).
5. Given "Write a conclusion as a commentary block" accepted, when the turn ends, then the new block is a clinical draft (amber row, "Drafted by the Assistant") and the Assistant's answer says a reviewer must approve it.
6. Given `GET /capabilities`, when it is read, then `block-author` lists exactly the seven tools above as fixed and `claude-sonnet-5-5`.
7. Given the `assistant.model` logs of acceptance 1, when they are read, then the orchestrator's calls carry fewer than 20 tools and the block author's calls carry its seven plus the client tools of the page.

## Constraints

- The runtime facts in the skills are copied from the runtime README and the executors; nothing invented; where the README is silent the skill says "not supported".
- No prompt text in TypeScript; files under 150 lines.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Creating analyses and offering block 2 (ticket 04); fixing failed blocks as a flow (ticket 05); measure blocks for CDS Hooks.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (the `.agent` file test covers the new files).
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
