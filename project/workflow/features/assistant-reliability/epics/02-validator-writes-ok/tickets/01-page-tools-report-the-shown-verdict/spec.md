# Ticket 01 · Page tools report the shown verdict

Feature: `assistant-reliability` · Epic: `02-validator-writes-ok` · Size: M · Depends on: `01-chart-rules-in-run/02-chart-data-rules-in-the-run`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 15)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md` (client tools)
- `docs/modules/02-analysis/analysis-assistant/brief.md`
- `apps/web/src/pages/analyses/analysis-run-tools.ts` (`BlockOutcome`, `outcomeOf`, `line`), `analysis-tools.ts` (`read_analysis`), `AnalysisClientTools.test.tsx`
- `apps/web/src/pages/analyses/run-progress.ts` (`failureText`, `BlockFailure`), `BlockFailureNotice.tsx`, `SelectableChart.tsx` (how a chart block is drawn from its result)
- `packages/ui/src/components/chart/chart-spec.ts` (`validateChartData`) and `chart-from-spec.tsx` (`SpecError`, the reason titles)
- `services/assistant/.agent/skills/product/tool-choice/SKILL.md` (the client tools table)

## Requirement

The three page tools answer, for every block they report, the verdict the page shows for it, so the Assistant reads what the person sees.

`run_block` and `run_analysis`:

- A chart block, or a compute block whose output is a chart, is `finished` only when the page draws it: the same check the chart component runs before drawing (`validateChartData` from `@helios/ui`, with the datasets the page hands the chart) finds no issue. Then its result is `{ "chart": { "drawn": true } }`. When the check finds issues, the block is reported `failed` with `error` `This chart's data could not be drawn: <path>: <message>; …` (the component's title and its issues), even if the run itself said ok.
- Every reported block carries a `line`, the sentence the Conversation shows: `Ran block N · 13 rows`, `Ran block N · 2 measures`, `Ran block N · chart drawn`, `Ran block N · failed: <first line of the error>`. `run_analysis` lists one `line` per block; its own `line` stays as today.

`read_analysis` adds to every block a `shown` field: `ok` when the block shows a result of the latest run (a chart that draws, a table, measures), `failed` with `reason` (the failure notice's text, or the chart draw issues) when the block shows a failure, `not-run` when it shows no result. A commentary block is `ok` when it has text. The field says what is on screen now; it does not run anything.

The tool descriptions say the verdict is what the page shows, and that `chart.drawn` means drawn on screen. `tool-choice` keeps its table (one row per tool) and its "Use it to" wording describes the new answers in one phrase each.

## Acceptance

1. Given a chart block whose run is ok but whose data repeats an id, when the Assistant calls `run_block` on it, then the answer is `status` `failed` with `error` starting `This chart's data could not be drawn:` and containing `Row id "a" repeats`, and `line` `Ran block N · failed: This chart's data could not be drawn…`.
2. Given a chart block that draws, when `run_block` runs it, then the answer is `finished` with `result.chart.drawn` `true` and `line` `Ran block N · chart drawn`.
3. Given a query block that returns 13 rows, then `line` is `Ran block N · 13 rows`; given a measure block with two measures, `Ran block N · 2 measures`.
4. Given `run_analysis` on an analysis whose chart cannot be drawn, then its `status` is `failed`, the chart block's entry is `failed` with the error of 1 and its own `line`, and the other blocks carry their lines.
5. Given `read_analysis` on an analysis where block 1 shows 2 rows, block 2 shows a failure and block 3 was never run, then the blocks carry `shown` `ok`, `failed` with `reason`, and `not-run`.
6. Given `pnpm --filter @titration/web test`, then tests cover 1 to 5 and the suite is green.

## Constraints

- The chart verdict comes from the same function the page draws with; no second implementation of the rules (AGENTS.md rule 3).
- The lines use the Conversation's vocabulary (AGENTS.md rule 9): `Ran block`, `rows`, `measures`, `chart drawn`, `failed`; nothing else is invented.
- The tools' input schemas do not change; existing fields keep their names.
- Nothing is logged with values or code.

## Out of scope

- Giving the Assistant the values of a result (issue #43).
- The service gate (ticket 02) and the prompt (ticket 03).
- Any change to how the page itself draws or shows a failure.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
