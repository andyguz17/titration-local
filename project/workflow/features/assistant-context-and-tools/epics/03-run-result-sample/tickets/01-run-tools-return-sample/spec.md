# Ticket 01 · Run tools return a sample

Feature: `assistant-context-and-tools` · Epic: `03-run-result-sample` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-context-and-tools/brief.md` (decisions 5 and 6, givens)
- `apps/web/README.md`, section "Client tools"
- `apps/web/src/pages/analyses/analysis-run-tools.ts` (`BlockOutcome`, `outcomeOf`, `lineOf`, `runBlockTool`, `runAnalysisTool`)
- `apps/web/src/pages/analyses/AnalysisClientTools.test.tsx` (the `run_block` and `run_analysis` cases)
- `apps/web/src/services/titration/openapi.gen.ts` (`Table { columns, rows, totalRows }`)
- `services/assistant/src/conversation/tools/block-run-count.ts`, `block-run-limit.ts` and `step-done.ts` (consumers of the `run_block` result: they wrap it and read `result.error`)

## Requirement

The client tools "Run block" (`run_block`) and "Run analysis" (`run_analysis`) return, for a block whose outcome is a table, what the Assistant needs to check the result:

```json
{ "rows": 14, "columns": ["week", "pending_rate"], "sample": [["2026-W01", 0.31]], "sampled": 14, "truncated": false }
```

- `rows` stays the real total, as today. `columns` are the column names the page's table shows, in order. `sample` holds the first rows in the table's order; `sampled` is how many; `truncated` is true when `sampled` is less than `rows`.
- The sample is bounded by two named constants: at most 30 rows and at most 6,000 characters of serialized sample, whichever is reached first. A text cell longer than 200 characters (a third named constant) is cut to that length and ends with "…". Other cell values go as they are.
- `run_analysis` applies the same per block and bounds the samples of the whole answer with a fourth named constant, 40,000 characters: blocks after the budget is spent return `columns` and `rows` with an empty `sample`, `sampled` 0 and `truncated` true.
- Measures, chart and error outcomes do not change. The line the person reads ("Ran block N · ok", the row count) does not change.
- The tool descriptions say what comes back: columns, a sample of the first rows and the total, and that a truncated sample is not the whole result.

## Acceptance

1. Given a block with a 14-row table, when `run_block` runs it, then the result has `rows` 14, the column names, 14 sample rows equal to the page's table, `sampled` 14 and `truncated` false (unit test).
2. Given a table of 200 rows, then `sampled` is 30 and `truncated` is true; given 20 rows of very long cells, then the sample stops before 6,000 characters and each cut cell ends with "…" (unit tests).
3. Given an analysis whose blocks together exceed the total budget, `run_analysis` returns later blocks with an empty sample and `truncated` true (unit test).
4. Given the stack is up, when a person asks the Assistant "Run block N and tell me what it shows" for a block with a small table, the answer quotes values from that table.
5. `apps/web/README.md` (Client tools) describes the table outcome and its limits; the Assistant-side consumers of the result behave as before (their tests green).

## Constraints

- Nothing the person sees changes: no table, label or line of the page.
- The constants are internal to the tool, named, in one place; no row count appears in any person-facing text.
- The outcome comes from the result the page already holds; no new request to Titration.
- `apps/web/src/shell/boundary.test.ts` stays green: pages never call the HTTP client.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- `read_analysis` returning samples.
- Summaries per column (minimum, maximum, last rows).
- Agent instructions and skills (ticket 02).
- Raising the body limit of the resume endpoint.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green; `pnpm --filter @titration/assistant test` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
