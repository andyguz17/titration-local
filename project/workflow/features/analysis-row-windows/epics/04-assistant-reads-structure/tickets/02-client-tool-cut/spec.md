# Ticket 02 · The page's run tools tell the Assistant when a table was cut

Feature: `analysis-row-windows` · Epic: `04-assistant-reads-structure` · Size: S · Depends on: `03-tables-load-on-scroll/04-three-pages-and-copy`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 13)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-row-windows/brief.md` (decisions 3, 6)
- `apps/web/src/pages/analyses/analysis-run-tools.ts` (lines 18 to 24 the sample limits, 83 to 119 `sampleOf` and `tableOutcome`, 128 the "Ran block" line, 143 and 173 the tool descriptions)
- `apps/web/src/pages/analyses/AnalysisClientTools.test.tsx`
- `apps/web/src/pages/analyses/blocks.ts` (the row-count texts after ticket `03-tables-load-on-scroll/04-three-pages-and-copy`)

## Requirement

The outcome the page's run tools give the Assistant for a table tells the truth about what the table holds, now that the page holds only the first rows:

- `rows` stays the table's `totalRows`; the outcome gains `storedRows`, `cut` (the table's `truncated`) and `totalKnown` (the table's `totalRowsKnown`).
- The existing `truncated` field of the outcome keeps its meaning, "the sample is not the whole result", and is now computed against `storedRows`, not against the rows the page holds.
- The sample is still taken from the first rows the analysis carries, under the existing limits (`SAMPLE_MAX_ROWS` and the character limits); it never asks for further windows.
- The line the person sees reads `Ran block 2 · more than 100,000 rows` for a cut query table and is unchanged otherwise.
- The descriptions of the run-block and run-all tools add one plain sentence: when `cut` is true the block produced more rows than the table keeps, and when `totalKnown` is false the real total is not known.

## Acceptance

1. For a table with `totalRows` 5000, `storedRows` 5000 and 500 rows on the page, the outcome reads `rows` 5000, `storedRows` 5000, `cut` false, `totalKnown` true, `truncated` true, and a sample of at most 30 rows (test).
2. For a cut query table (`totalRows` 100000, `storedRows` 100000, `truncated` true, `totalRowsKnown` false) the outcome reads `cut` true and `totalKnown` false, and the line reads `Ran block 2 · more than 100,000 rows` (test).
3. For a table of 5 rows the outcome is as before plus `storedRows` 5, `cut` false, `totalKnown` true, and `truncated` false (test).
4. The two tool descriptions contain the word `cut`.

## Constraints

- No request for rows from a client tool.
- Vocabulary of AGENTS.md rule 9; the Assistant's line stays one line.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The MCP tools (ticket 01 of this epic).
- Changing the sample limits.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass. The names of the new tests contain "cut".
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
