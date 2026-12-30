# Ticket 01 · An option that is already on the page

Feature: `assistant-options-non-chart` · Epic: `03-already-on-the-page` · Size: M · Depends on: `02-option-without-drawing/01-offer-without-drawing`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/02-analysis/assistant-options-non-chart/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-non-chart/brief.md` ("The contract of a choice", decisions 1, 4, 6, 11, 12)
- `docs/decisions/0045-assistant-offers-options-inside-the-analysis.md`
- `services/assistant/src/conversation/tools/offer-options.ts` (schema, `shapeProblems`, `resultOf`, `endChoice`, the notes given after a choice) and its spec
- `services/assistant/src/conversation/send-turn/turn-recorder.ts` (how `waitingFor.chosen` is filled), `services/assistant/src/conversation/turn.ts`
- `services/assistant/src/conversation/resume-turn/resume-turn.request.ts` (the limits of chosen ids), `resume-turn.handler.ts` and their specs

## Requirement

An option of `offer_options` may carry `onPage: true`: it stands for something the page has today.

- Such an option is not drawn and is never `notPossible`; `onPage: true` with `source`, `notPossible` or calculations is refused with a message the Assistant can act on. It is stored and sent to the web with `onPage: true`.
- `waitingFor.chosen` of a new wait holds the ids of the `onPage` options of the first set. When a request for more adds a set, the ids of its `onPage` options are added to what the person had ticked.
- Resuming with a choice accepts as many ids as a request for more accepts today.
- When the choice has `onPage` options, the result given to the Assistant names three lists, each entry with id and name: what stays (on the page and chosen), what is new (chosen and not on the page, with `source` when drawn) and what leaves (on the page and not chosen), together with a note that the page must end with exactly what stays and what is new, in one change. A choice with no `onPage` option gives today's result.
- ADR 0045 gains the amendment for `onPage`, the starting ticks and the three lists.

## Acceptance

Observable statements; the validator checks them from the outside.

1. An offer with two `onPage` options and two new ones waits with `waitingFor.chosen` equal to the two `onPage` ids, in the order of the options.
2. `onPage: true` with `source`, with `notPossible` or with a calculation is refused.
3. After a request for more whose new set has one `onPage` option, `waitingFor.chosen` holds what the person sent plus that id, with no id twice.
4. Resuming with one `onPage` id and one new id gives a result where what stays has the first, what is new has the second and what leaves has the other `onPage` option.
5. Resuming a choice of seven ticked ids across two sets is accepted.
6. Resuming a choice with no `onPage` option gives the result of today.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"); every text the person reads is in plain words.
- The product never knows what is being chosen: no code, test name, type or text says "filter" or "control". Filters are only the example the board draws.
- No mocked data, no example values and no compared or sent magic strings in product code (a typed field decides, never a word inside a text).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- The Assistant's answers are its own: tests assert typed fields and tool calls, never prose.
- The service does not change the page itself: the Assistant does, with the tools it has.

## Out of scope

- Verifying that an `onPage` option is truly on the page: the page is free code; the guidance (ticket 04) covers it.
- Any web or `@helios/ui` change.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
