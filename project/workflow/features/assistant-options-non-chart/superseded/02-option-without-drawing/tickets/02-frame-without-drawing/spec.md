# Ticket 02 · Show an option with nothing to draw

Feature: `assistant-options-non-chart` · Epic: `02-option-without-drawing` · Size: M · Depends on: `02-option-without-drawing/01-offer-without-drawing`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`, `apps/web/README.md`
- `docs/modules/02-analysis/assistant-options-non-chart/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-non-chart/brief.md` ("The contract of a choice", decisions 9, 10)
- `apps/web/src/services/assistant/assistant.contract.ts` (`OfferedOption`)
- `apps/web/src/artifact-frame/messages.ts` (`OfferedOption`, `readOfferedOption`) and `messages.test.ts`
- `apps/web/src/artifact-frame/frame/offer-block.tsx`, `offer-source.ts`, `offer-measure.ts`, `main.tsx`, `offer.test.tsx`
- `apps/web/src/stores/check-runs.ts`, `apps/web/src/page-check/CheckFrames.tsx`, `apps/web/src/pages/conversation/checkAnalysisPage.ts`

## Requirement

The web takes an option that is possible and has no `source`, on every path an option travels (the contract, the message to the frame, the server page check, the measure), and the block shows it with no drawing: the tick box, the name and the line, the box as tall as its text. It can be ticked, counted and sent like any other.

An option with a `source` is drawn as today, and when its drawing fails it shows today's line; an option with no `source` never shows that line. The page check and the measure take into account only options that have a `source`.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A waiting offer whose options have no `source` shows each with name and line, no drawing, no "This piece could not be shown".
2. An offer that mixes a drawn option and one with no `source` shows the first with its drawing and the second without.
3. Ticking an option with no `source` and pressing the primary button sends its id.
4. A message to the frame with an option holding an unknown extra key is still refused.
5. The page check of an analysis with a waiting offer of options with no `source` reports no problem for them.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"); every text the person reads is in plain words.
- The product never knows what is being chosen: no code, test name, type or text says "filter" or "control". Filters are only the example the board draws.
- No mocked data, no example values and no compared or sent magic strings in product code (a typed field decides, never a word inside a text).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- A page in `apps/web` is library parts plus store reads: no custom CSS beyond layout, no hand-written interactive element.

## Out of scope

- Ticks on arrival and anything about `onPage` (epic 03).
- Texts of the block (ticket 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
