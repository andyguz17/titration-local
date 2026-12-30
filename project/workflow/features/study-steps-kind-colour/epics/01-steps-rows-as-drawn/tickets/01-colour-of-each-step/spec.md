# Ticket 01 · The colour of each step in its row

Feature: `study-steps-kind-colour` · Epic: `01-steps-rows-as-drawn` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/design/mockups/conversation-first/gen/study.css`, lines 18-24 (colour of each kind), 57-58 (pointed row) and 197-205 (the row)
- `docs/design/mockups/conversation-first/gen/study_boards.py:289` (markup of the row)
- `apps/web/src/pages/study/StudyQuestionSteps.tsx` (the rows)
- `apps/web/src/pages/study/studyQuestionView.ts` (`TOKENS`, `namedSteps`, `lanesSteps`, `LEGEND`)
- `apps/web/src/shell/StudyQuestionPage.test.tsx` (existing test of the page)

## Requirement

Each row of Steps on the page of one question is drawn as the boards `Study-Question` and `Study-Question-Agent` draw it: number, a square in the colour of the kind of step, name, time.

The colour of a step comes from one place in `studyQuestionView.ts`, which the list, the lanes and the legend all use. It answers `chart-5` for a failed step whatever its kind, and the colour of its kind otherwise.

## Acceptance

1. Given a question with steps, when its page opens, then every row has a 10 by 10 px square between the number and the name.
2. The square of a step is `chart-1` when an actor thinks, `chart-2` when a tool is used, `chart-6` when the page is checked and `chart-3` when the answer is written: the colours of the legend.
3. A failed step, a tool or a thinking step, has a `chart-5` square and the word "failed" in the danger colour, semibold. Times of other steps stay muted.
4. The picked row, and only it, has the board's tint of the first series colour as its ground and its name in bold. Picking another row moves both.
5. Rows are 36 px high at any name length; a name that does not fit is cut with an ellipsis on one line.
6. A pointed row changes its ground, except the picked one, which keeps its tint.
7. All of it holds in the light and the dark theme. The text a row exposes is unchanged: number, name, time.

## Constraints

- Colours come from tokens, never hex. Tailwind needs literal class names: a map from token to `bg-chart-N`, never a class built from a string.
- The square is decorative: `aria-hidden`, no text. Keep `aria-current="step"` and the word "failed", so colour is never alone.
- Keyboard focus on a row stays visible, with the focus ring of the tokens.
- The board's 4 px shift of a pointed row happens only when motion is allowed (`motion-safe`).
- The row stays the native button it already is. The report says so, and says that the tint follows the board over the library's grey for a current row, so the pull request can state both.
- No new test for colours or classes; the existing tests pass unchanged.

## Out of scope

- The look of the lanes, the legend and the detail of the picked step
- Changes in `packages/ui`
- Edits to the boards, the briefs or `ROADMAP.md`

## Definition of done

- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
