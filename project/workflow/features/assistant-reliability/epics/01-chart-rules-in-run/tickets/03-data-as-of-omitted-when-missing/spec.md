# Ticket 03 · Data as of omitted when missing

Feature: `assistant-reliability` · Epic: `01-chart-rules-in-run` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 9, 10, 13, 15)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/02-analysis/analysis-runs/brief.md`, the source line under each result
- `apps/web/src/pages/analyses/analysis-format.ts` (`formatDataAsOf`)
- `apps/web/src/pages/analyses/blocks.ts` (`sourceLineTail`) and `blocks.test.ts`
- `apps/web/src/pages/analyses/document.ts` and `views.ts` (callers that already guard a missing value)
- `apps/web/src/pages/analyses/AnalysisViewsLine.tsx`

## Requirement

A source line never prints `NaN`. When a result, an analysis or the views line has no data-as-of value, or a value that is not a date, the `data as of …` words are left out and the rest of the line stays as it is (run, version). Every caller of the formatter behaves the same way: block source lines in the Editor and the Document, the views line, and the Assistant answer view.

## Acceptance

1. Given a block whose result has `dataAsOf` `null`, when its source line renders, then it contains the run and version words and no `data as of` and no `NaN`.
2. Given a block whose result has `dataAsOf` `"not a date"`, then the same as 1.
3. Given a block whose result has a valid ISO `dataAsOf`, then the source line ends with `data as of <local minute>` as today.
4. Given the views line with no data-as-of, then it shows no `NaN`.
5. Given `pnpm --filter @titration/web test`, then tests cover 1 to 4 and the suite is green.

## Constraints

- Vocabulary: `data as of` stays the only wording (AGENTS.md rule 9); nothing new is invented for the missing case.
- One formatter decides; callers do not each reimplement the guard (AGENTS.md rule 3).

## Out of scope

- Why the service leaves `dataAsOf` null (the data source did not report one); no backend change.
- Any change to the Runs list or run detail copy.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
