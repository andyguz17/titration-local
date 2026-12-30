# Ticket 03 · Panel, composer and the answer

Feature: `assistant-options` · Epic: `03-options-in-the-page` · Size: M · Depends on: `03-options-in-the-page/02-frame-draws-options`, `02-offer-and-wait/02-answer-the-offer`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options/brief.md` (decisions 2, 3, 6, 7, 9 to 13)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options/proposal/P1-Options-In-Place.png`, `P2-Chosen.png`, `P3-Cancelled.png` and, once ticket `01-design-fold/01` is done, `docs/design/mockups/conversation-first/project/Options.dc.html` with the rules it uses in `conversation-first.css`
- `apps/web/README.md` ("Conversation pages", "Stores")
- `services/assistant/README.md` (the `options` event, the kind of wait and the answer, written by epic 02)
- `apps/web/src/services/assistant/assistant.contract.ts`, `index.ts`
- `apps/web/src/stores/assistant.ts`, `assistant.turns.ts`, `assistant.question.ts`, `assistant.types.ts`, `assistant.pause.test.ts`
- `apps/web/src/pages/conversation/ConversationPage.tsx`, `AnalysisPanel.tsx`, `AnalysisVersionView.tsx`, `ShownPageFrame.tsx`, `AnalysisPageFrame.tsx`, `AnalysisSource.tsx`
- `apps/web/src/pages/conversation/ConversationComposer.tsx`, `composer-placeholder.ts`, `composer-placeholder.test.ts`
- `apps/web/src/shell/useOpenAnalysis.ts`, `AssistantQuestionView.tsx`

## Requirement

The web knows the new kind of wait and connects the frame's block to the Assistant.

- Contract and store: the `options` event, `waitingFor` of kind `options` and the answers `chosen` and `cancelled` are part of the web's assistant contract; the store folds them like a question, including after a reload.
- Panel: when the conversation's last turn waits with an offer for an analysis, the panel opens that analysis (if closed), on its latest version (leaving an earlier one), in Visual, loads the page with the offer and scrolls the block into view once. The header and the version line are as without an offer. Source shows the source of the analysis without the options; Save to Library and Export act on the analysis as without an offer.
- Add the N chosen and Add all resume the turn with `chosen`; Cancel with `cancelled`. While the answer is being sent the block is disabled; when the turn is no longer waiting the page is loaded without the offer. A refused answer leaves the block enabled, with the product's existing line for an answer that could not be sent.
- Composer while an offer waits: placeholder "Or say which one you want in your own words"; the line under it "An open question gets options to choose from. A precise one is done as asked." in the place of the version note. Words sent are the answer (the store sends them the way it sends words to a waiting question). With no offer waiting the composer is as today.
- Conversation: the step of the offer shows, once answered, the product's existing answered line with the recorded answer ("Answered: <names joined by a comma>", "Answered: Cancel", or the words typed). While it waits, the thread shows nothing more than the Assistant's text.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a conversation whose last turn waits with an offer, when its page opens (also after a reload, also with the panel closed, also with `version=1` in the address while version 2 exists), then the panel shows the latest version in Visual with the block of options.
2. Given the block with one option ticked, when "Add the 1 chosen" is pressed, then one resume request carries `chosen` with that id, the block disables and, once the turn continues, goes.
3. Given the block, when Cancel is pressed, then one resume request carries `cancelled`, the block goes and the version line is unchanged.
4. Given an offer waiting, then the composer's placeholder and line are the two texts above; given none, they are today's.
5. Given an offer waiting, when Source is chosen, then the source shown has none of the options' text.
6. Given an answered offer, then the thread shows "Answered: " followed by the recorded answer.
7. The web README ("Conversation pages") documents the offer in the panel and the composer.

## Constraints

- The address is the state of the panel (`useOpenAnalysis`); no second source of truth.
- `boundary.test.ts` stays green.
- No modal, no popover; the options never cover the conversation.
- Vocabulary of rule 9.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The orb and the tag for a waiting choice (`assistant-question-waiting-mark`).
- The pill "You chose" and the turn's list (`conversation-turn-summary`).
- Making "More options" work.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
