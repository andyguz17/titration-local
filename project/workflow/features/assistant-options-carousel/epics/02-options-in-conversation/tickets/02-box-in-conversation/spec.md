# Ticket 02 · The box in the conversation

Feature: `assistant-options-carousel` · Epic: `02-options-in-conversation` · Size: M · Depends on: `01-box-parts/02-options-box`, `02-options-in-conversation/01-option-drawn-alone`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20, 21)
- `docs/modules/02-analysis/assistant-options-carousel/brief.md` (the decided behaviour; every text the product draws is under Behaviour)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-carousel/brief.md` (decisions table)
- `.agents/skills/ui/SKILL.md`, `apps/web/README.md`
- `apps/web/src/shell/AssistantConversation.tsx`, `AssistantQuestions.tsx`, `AssistantAnswerView.tsx`, `AssistantOfferAnswers.tsx`
- `apps/web/src/stores/assistant.ts` (`answerOffer`, `offerAnswers`, `lastPersonWait`, `consume`), `assistant.offer.ts`, `assistant.turns.ts`
- `apps/web/src/pages/conversation/ConversationComposer.tsx`, `composer-placeholder.ts`, `useWaitingOffer.ts`, `OfferNotSent.tsx`, `ConversationPage.tsx` (`useOpenOfferedAnalysis`)
- `apps/web/src/services/assistant/assistant.contract.ts` (the offer types)

## Requirement

A turn that waits for a choice of options shows the box of ticket 01-box-parts/02 in the conversation, after the Assistant's sentence of that turn, as the last thing in the conversation.

- **What it shows.** Every option of the choice, each drawn by the part of ticket 01. The question is the one the Assistant gave; the line of why shows only when the options are rows.
- **Ticks and the option in view** belong to the choice. They are kept in the browser, per choice, so they are there after a reload in the same browser and after the choice gets more options; they are forgotten when the choice is answered or cancelled. Nothing is ticked when a choice arrives, and the first option is in view.
- **Answers.** "Add the N chosen" and "Add all N" answer the choice with those options; "Cancel" cancels it; what follows is what follows today (the line "You chose …" or "You cancelled the options", the Assistant adds them as one version). While the answer is sent the box is off. If the answer is not taken, the box stays with its ticks and the line that says so today shows under it.
- **The panel.** When options arrive for an analysis that is not open, it opens on its latest version, Visual, as today; nothing scrolls and nothing is drawn inside its page.
- **The composer while the box waits.** Placeholder "Say which one you want, or ask for other options". Under it, the line of every question of the Assistant: "The Assistant is waiting for your answer above". What the person types is sent as today.

## Acceptance

Observable statements; the validator checks them from the outside.

1. After an open request the last thing in the conversation is the box "Options for the analysis"; the composer's placeholder is "Say which one you want, or ask for other options" and under it reads "The Assistant is waiting for your answer above".
2. Nothing is ticked on arrival and the head reads "1 of N".
3. Ticking two options and reloading the page shows the same options with the same two ticked.
4. "Add the 2 chosen" removes the box, the conversation names the two on the person's side, and the analysis reaches the next version with them.
5. "Cancel" removes the box and the analysis stays on its version.
6. "Add all N" adds every option that can be added.
7. A unit test covers: the ticks of a choice survive a new set of the same choice and are forgotten once it is answered.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"). Every text the person reads is the one the feature brief gives, word for word.
- The boards are followed strictly for layout, controls, states and the texts the product draws; the drawings, the names of the options and the Assistant's sentences on them are examples (rule 21). Never style, force or test the inside of a drawing.
- No test of looks: no assertion on colours, borders, shadows or class names.
- No mocked data, no examples and no magic strings in product code; reuse what exists.
- No timer or threshold to hide a loader.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Removing the block from the page of the analysis (ticket 03): until then both may show.
- The eye (epic 03): the box is given no handler for it here.
- What typing in the composer does to the choice (epic 04).
- The orb in the top bar and the mark in the list of conversations.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
