# Ticket 03 · Ticked on arrival, after a reload and after more options

Feature: `assistant-options-non-chart` · Epic: `03-already-on-the-page` · Size: M · Depends on: `03-already-on-the-page/01-offer-on-the-page`, `03-already-on-the-page/02-ui-foot-and-buttons`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`, `apps/web/README.md`
- `docs/modules/02-analysis/assistant-options-non-chart/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-non-chart/brief.md` ("The contract of a choice", decisions 4, 6, 11, 12, 13)
- `apps/web/src/services/assistant/assistant.contract.ts`, `apps/web/src/artifact-frame/messages.ts`
- `apps/web/src/stores/assistant.offer.ts` (`withOffer`, `withMoreAsked`, `answerPieces`), `assistant.turns.ts`, `assistant.ts` (`answerOffer`, `resumeAnswerOf`) and the offer tests
- `apps/web/src/pages/conversation/useWaitingOffer.ts`, `apps/web/src/artifact-frame/frame/offer-block.tsx`, `offer.test.tsx`, `apps/web/src/shell/ConversationOffer.test.tsx`

## Requirement

The web carries `onPage` of an option from the service to the block, and the options that are on the page are ticked whenever the block shows without the person having unticked them:

- when the options arrive during the turn;
- when the conversation is opened again or the page is reloaded;
- when a request for more brings a set with options on the page (they are ticked, and what the person had ticked or unticked before the request stays as they left it).

The choice sends every ticked id; the line in the conversation after choosing is today's answered line with the names of what was ticked. Cancel is as today.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Options with `onPage` arrive ticked in the block the moment the turn starts waiting, without a reload.
2. After a reload the same options are ticked.
3. The person unticks one on the page, asks for more, and on return that one is still unticked.
4. Pressing "Use the N chosen" sends the ticked ids of every page and the conversation shows the answered line with their names.
5. A message to the frame where `onPage` is not a boolean is refused.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"); every text the person reads is in plain words.
- The product never knows what is being chosen: no code, test name, type or text says "filter" or "control". Filters are only the example the board draws.
- No mocked data, no example values and no compared or sent magic strings in product code (a typed field decides, never a word inside a text).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- A page in `apps/web` is library parts plus store reads: no custom CSS beyond layout, no hand-written interactive element.

## Out of scope

- The block's texts and counts (ticket 02).
- What the Assistant does after the choice (tickets 01 and 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
