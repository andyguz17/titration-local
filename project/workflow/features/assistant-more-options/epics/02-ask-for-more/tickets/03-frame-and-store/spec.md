# Ticket 03 · The web: send the request, show the sets, keep the ticks

Feature: `assistant-more-options` · Epic: `02-ask-for-more` · Size: M · Depends on: `02-ask-for-more/01-more-in-the-same-choice`, `02-ask-for-more/02-ui-pages-and-chosen`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/02-analysis/assistant-more-options/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-more-options/brief.md` (decisions table)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-more-options/brief.md` ("The contract of a choice")
- `apps/web/src/services/assistant/assistant.contract.ts`
- `apps/web/src/artifact-frame/messages.ts`, `frame/offer-block.tsx`, `frame/offer-source.ts`, `frame/offer-place.ts`, `frame/offer-measure.ts`, `useArtifactFrameHost.ts` and `frame/offer.test.tsx`, `messages.test.ts`
- `apps/web/src/stores/assistant.ts` (`answerOffer`, `offerAnswers`), `stores/assistant.offer.ts`, `pages/conversation/useWaitingOffer.ts`, `OfferNotSent.tsx`, `shell/AssistantOfferAnswers.tsx`, `shell/useOpenOfferedAnalysis.ts`
- `apps/web/frame-test/offer.spec.ts` with `harness.tsx` (`pnpm --filter @titration/web test:frame`)
- `apps/web/README.md`

## Requirement

The conversation page carries the request for more from the block inside the analysis to the Assistant and shows what comes back.

- The web contract follows "The contract of a choice": sets, chosen, the `more` answer.
- The frame draws every set of the waiting choice through the block of `@helios/ui`, each option drawn once and kept when the page changes; the block's height follows the page in view.
- Pressing "More options" sends the sentence and the ticked ids. When the new set arrives the block shows it and what was ticked is still ticked.
- After a reload the block comes back with every set and with the ticks of `waitingFor.chosen`; it opens on the last set.
- Both add buttons send the ids the block reports, from any set; Cancel and typed words work as today.
- The conversation shows, in order, one line per request: More options asked: “the sentence”, in the form of the answered line the product has; then the Assistant's answer.
- Choosing Source and back to Visual keeps the sets and the page in view.

## Acceptance

Observable statements; the validator checks them from the outside.

1. After "More options" with a sentence, the block shows a second page with new options and the conversation shows "More options asked: “<sentence>”" followed by an answer of the Assistant.
2. An option ticked before the request is still ticked after it and after a reload of the page.
3. After a reload the block shows the last set and as many dots as sets.
4. "Add the N chosen" with ticks on two pages ends with the block gone, the next version, and an answered line that names every chosen option.
5. Cancel on a choice with two sets ends with the block gone and the same version.
6. A second request adds a third page and a second line in the conversation; the field holds the second sentence.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"); every text the person reads is in plain words.
- The web never talks to the Assistant service outside the existing service layer; no new endpoint on the web side.
- Ticks stay local between requests (decision 13); do not store them anywhere new.
- Rule 12: do not log the sentence.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The loader and the failed request (ticket 04).
- Restyling the answered line (`conversation-turn-summary`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
