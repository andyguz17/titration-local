# Ticket 01 · Grounded block author

Feature: `analysis-one-shot` · Epic: `03-blocks-that-run` · Size: M · Depends on: `01-knowledge-library/03-skills-rewritten-to-the-template`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 13)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/.agent/README.md` and `skills/TEMPLATE.md`
- `services/assistant/.agent/agents/block-author.md`
- `services/assistant/.agent/skills/blocks/*/SKILL.md` (sql, compute, chart, commentary) and `product/tool-choice`
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts`
- `services/mcp/Hfs/HfsTools.cs` (`hfs_run_sql`: 50 rows default, 500 max, `truncated`), `services/mcp/Titration/ViewTools.cs`
- `services/titration/README.md`: the Analyses paragraph on views (`rowCount`, columns with `meaning`) and the HFS paragraph (SQLite dialect, one SELECT, parameters bound by name)
- `services/titration/Titration.Application/Analyses/Runs/Execution/ChartSpecs.cs` (chart spec, 2000-row cap) and `SqlBlockExecutor.cs` (`-- output: <name>`)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-one-shot/brief.md` (decisions 8, 12, 13) and `research/tests-pending-at-discharge.md` (the Pitfalls section, as an example of what grounded means)

## Requirement

The block author's agent file and the four block skills state, as knowledge and checks (not as a fixed procedure), what makes a block deliverable:

- **Grounded.** Every view, column, output name and parameter the code names exists: views and columns from `titration_list_views` / `hfs_get_view_definition`, outputs and their columns from `read_analysis` (the earlier blocks' `-- output:` names and the columns their last result shows). The author never guesses a name; when the data lacks what the task asks (a field, a price, a provider role), it says so in its closing sentence and offers the closest real thing instead of inventing. It never fabricates a value, a count or a sample row in commentary.
- **Tested.** SQL is run with `hfs_run_sql` with a small limit before it is returned, as today; a compute block names only inputs that exist; a chart names an output produced by an earlier block and columns that exist in it, with the kind of chart that fits the shape (a time series for weekly counts, bars for a top list).
- **Sized.** Results are shaped for reading: aggregate in SQL instead of listing rows; a row-level block is limited and meant to stay out of the Document; the author states the expected shape in its closing sentence ("Returns about 13 rows: week, pending_rate"). A result above 2,000 rows is wrong for a chart source and a sign to aggregate.
- **Parameters and dialect.** `:period_start`, `:period_end`, `:service_line` bound by name; `all` means every service line; SQLite idioms (already in the sql skill) kept.
- **Fix tasks.** On a fix task the author reads the error, changes only what it needs, keeps the output name and columns so later blocks still work, and treats an empty or oversized result as something to fix (widen the filter, aggregate), as today's file begins to say.

The agent file and the skills stay under 150 lines each and follow the template. `agent-knowledge-files.spec.ts` gains assertions for: the never-invent rule, the "state the expected shape" rule, the chart-on-an-existing-output rule, and the empty-or-oversized rule.

## Acceptance

1. Given the worktree, when a person reads `block-author.md` and the four block skills, then each of the five points above is stated once, in the file where it belongs, and the unit tests assert them.
2. Given the service running with the sample data, when the orchestrator delegates "a chart of pending tests per week" on the sample analysis, then the chart block the author returns names an existing output and renders after a run (observed through the web, with ticket 02 in place, or through the turn's stored steps: `hfs_run_sql` called before the code is returned).
3. Given a task for a field the views do not have, when delegated, then the author's closing sentence says the field does not exist and names the real alternative; no code references the missing field.
4. All assistant tests green.

## Constraints

- Knowledge, not a script: the files say what is true and what to check, not a numbered sequence to follow regardless of the task.
- Product vocabulary; English; no person or customer names.
- No change to tool code or to the orchestrator (ticket 02).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Running the block after writing (ticket 02) and the attempt limit (ticket 03).
- TPAD knowledge (epic 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
