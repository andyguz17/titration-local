# Ticket 01 · Controls in the page and their requests

Feature: `analysis-artifact` · Epic: `06-page-controls` · Size: M · Depends on: `05-panel/02-live-fill`, `03-calculation-runs/02-reads-refresh-and-limits`

## Read first

- `docs/modules/02-analysis/analysis-artifact/brief.md` (the feature)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (the contracts of this ticket come from it)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `apps/web/README.md` ("Conversation pages", "Client tools", "Stores", "Titration types")
- `docs/design/modules/02-analysis/brief.md` (Decision log v2: the page and its controls are the analysis' own)
- `apps/web/src/artifact-frame/` and the store and service that `05-panel/02-live-fill` added for the requests of a page
- `packages/ui/src/page/` (`Select`, `PeriodPicker`, `Button`, `useCalculation` and its `refresh`)

## Requirement

Use case: **AnswerPageRequest** (extended).

- **Parameters.** `useCalculation(name, parameters)` with other values is another request: the part that asked shows its loading state and then the new result, and no other part is touched. Going back to values already asked for shows their result at once from what the app holds, without a request to titration.
- **The same request once.** Two parts that ask for the same calculation with the same values share one request.
- **Refresh.** `refresh()` of a result, which the kit's Try again and a page's own button call, asks titration again with `refresh` true for that calculation and those values only.
- **Too many.** When titration answers 429, the part shows the kit's failed state with "This analysis is asking for too much at once." and its Try again.
- **Values that are not accepted.** When titration answers 422 for the parameters, the part shows the failed state with the reason titration gave.
- No turn is sent and no tool of the Assistant is called for any of this.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the test page, when "two" is picked in its Label control, then "Chosen" shows `two`, exactly one request for the calculation `echo` with `label` `two` is sent, none for `totals`, and "Rows" keeps its number without a loading state.
2. Given "one" is picked again, then "Chosen" shows `one` and no request for `echo` is sent.
3. Given Try again is pressed on "Broken", then one request for `boom` is sent with `refresh` true and none for another calculation.
4. Given a page whose two parts read `totals`, then one request for `totals` is sent when it opens.
5. While these happen, no request goes to the Assistant service.

## Constraints

- A value typed or picked in the page reaches titration only as a parameter value of a declared parameter; titration decides what is accepted.
- The app holds results for the open analysis and revision only; a new revision starts clean.
- No timer in the page: nothing asks again by itself.
- A test guards the contract with titration for refresh and for 429 (AGENTS.md rule 20).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A row of choices drawn by the product: decided against (Decision log v2).
- Run again and a schedule for the whole analysis (`analysis-runs-and-schedule`).
- The cap itself (titration, `03-calculation-runs/02-reads-refresh-and-limits`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
