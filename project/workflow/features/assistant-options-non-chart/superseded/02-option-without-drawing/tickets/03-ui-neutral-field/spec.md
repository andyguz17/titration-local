# Ticket 03 · The block's texts when nothing is drawn

Feature: `assistant-options-non-chart` · Epic: `02-option-without-drawing` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-non-chart/brief.md` (decisions 3, 9, 10)
- `packages/ui/src/components/options/options-offer.tsx`, `option-choice.tsx`, `options-offer.stories.tsx`, `options-offer.test.tsx`
- `docs/design/mockups/conversation-first/project/Options-Filters.dc.html` and the rules `.px-card`, `.px-optsfoot`, `.px-more` in `conversation-first.css`

## Requirement

In the block of options of `@helios/ui`, when no option of the whole choice (every page) has a drawing:

- the foot shows no line "Drawn with your data. Hover a chart to read its values.";
- the field's placeholder is "None of these? Say what you want instead".

A choice with at least one drawing keeps today's line and placeholder. An option with no drawing has no empty place for one; in a row of two, the boxes are as tall as the taller text. Buttons, counts, pages and the chosen line are as today.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A choice of four options with no drawing shows no "Drawn with your data" and the placeholder "None of these? Say what you want instead".
2. A choice with one drawn option and three not drawn shows today's foot line and today's placeholder.
3. A choice of two pages, drawings only on the first, keeps today's texts on both pages.
4. A story shows a choice with no drawings.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"); every text the person reads is in plain words.
- The product never knows what is being chosen: no code, test name, type or text says "filter" or "control". Filters are only the example the board draws.
- No mocked data, no example values and no compared or sent magic strings in product code (a typed field decides, never a word inside a text).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Options that stand for something on the page (epic 03, ticket 02).
- The composer's placeholder: it stays as it is.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
