# Ticket 01 · Offer an option with nothing to draw

Feature: `assistant-options-non-chart` · Epic: `02-option-without-drawing` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/02-analysis/assistant-options-non-chart/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-non-chart/brief.md` ("The contract of a choice", decisions 3, 10, 14, 15)
- `docs/decisions/0045-assistant-offers-options-inside-the-analysis.md`
- `services/assistant/README.md`, `services/assistant/src/conversation/tools/README.md`
- `services/assistant/src/conversation/tools/offer-options.ts` (the option type, the schema, `shapeProblems`, `checkedOffer`, `resultOf`, the tool description) and its spec
- `services/assistant/src/conversation/infrastructure/offer-check.ts`, `offer-repeats.ts` and their specs
- `services/assistant/src/conversation/resume-turn/` (handler, request and specs), `services/assistant/src/conversation/turn.ts`

## Requirement

`offer_options` accepts an option that is possible and is not drawn. In the tool's input it says so with `drawn: false` and carries no `source`. What is stored on the waiting turn and sent to the web is the option without `source`.

- A possible option with neither `source` nor `drawn: false` is refused with today's message; `drawn: false` together with `source`, with `notPossible` or with calculations is refused, each with a message the Assistant can act on.
- The check of an offer skips drawing for such an option; names are still unique in the choice and against earlier sets (a repeat is refused as today). A choice where no option is drawn renders nothing and passes when the rest holds.
- Resuming with a choice accepts the ids of options that are not drawn. The result given to the Assistant lists each chosen option with its id and name, and its `source` only when drawn.
- The tool's description says an option may stand for any change of the page, drawn when there is something to draw.
- ADR 0045 gains an amendment that states these two forms of a possible option.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A call with one drawn option and one with `drawn: false` is accepted; the waiting turn's second option has an id, a name and a line, and no `source`.
2. A possible option with no `source` and no `drawn: false` is refused.
3. `drawn: false` with `source`, with `notPossible` or with a calculation is refused.
4. Two options with the same name, one drawn and one not, are refused as a repeat.
5. Resuming with the id of an option that is not drawn ends the wait and the result names it without a `source`.
6. Every existing test of the offer, the check and the resume passes unchanged in meaning.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"); every text the person reads is in plain words.
- The product never knows what is being chosen: no code, test name, type or text says "filter" or "control". Filters are only the example the board draws.
- No mocked data, no example values and no compared or sent magic strings in product code (a typed field decides, never a word inside a text).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- The Assistant's answers are its own: tests assert typed fields and tool calls, never prose.

## Out of scope

- `onPage` and the result with what stays and what leaves (epic 03).
- The guidance in `.agent/` (epic 03, ticket 04).
- Any web or `@helios/ui` change.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
