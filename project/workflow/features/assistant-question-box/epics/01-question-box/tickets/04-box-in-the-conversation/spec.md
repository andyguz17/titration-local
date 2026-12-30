# Ticket 04 · The box in the conversation

Feature: `assistant-question-box` · Epic: `01-question-box` · Size: M · Depends on: `01-question-box/01-box-component`, `01-question-box/02-answers-bubble-and-waiting-line`, `01-question-box/03-ask-tool-carries-the-box`

## Read first

- `docs/modules/01-conversation/assistant-question-box/brief.md` (Behaviour, States, Scenarios S1 to S11)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-question-box/brief.md` (decisions 3, 4, L1, L2, L3; pending row 363 of `docs/design/05-pending.md`)
- `AGENTS.md` (rules 1, 2, 3, 9, 10, 13, 15, 20, 21)
- `.agents/skills/ui/SKILL.md` (the app composes, the library draws), `apps/web/README.md`
- `apps/web/src/stores/assistant.question.ts`, `assistant.ts` (`answer`, `lastPersonWait`, 583, 794-803), `assistant.turns.ts`, `assistant.types.ts`
- `apps/web/src/shell/AssistantQuestionView.tsx` and its consumers: `AssistantConversation.tsx`, `AssistantPlanSteps.tsx`, `AssistantTurnStatus.tsx`, `AssistantOfferAnswers.tsx`, `trace.ts`, `AssistantConfirmation.tsx`
- `apps/web/src/pages/conversation/ConversationComposer.tsx` (`momentOf`, `noteOf`, footnotes), `composer-placeholder.ts`, `useAskNumberSource.ts`
- `apps/web/src/services/assistant/assistant.contract.ts`, `services/assistant/README.md` (Questions, after ticket 03)
- The parts of tickets 01 and 02 in `packages/ui`

## Requirement

A waiting ask of the Assistant is drawn in the conversation as the box of `@helios/ui`, on the Assistant's side after its text of that turn, and behaves as the brief says:

- One question in view. The primary button and the arrows move between questions without losing what was picked or typed. The suggested or assumed answer comes picked.
- Nothing is sent before the last button; then all the answers go in one resume. In a box without a foot, picking a row sends it.
- The second action, when the box has one, sends that choice with no answers.
- The fixed parts of a kind (ticket 03) are drawn by the product from the kind, never from text the Assistant sent: for `publish` the title "Before I publish", the foot "Your answers become rules in the Guide.", "Publish as it is" and "Next"; for `which-saved` the title "Which one do you want to work on?" and the general frame (its label "N saved", the facts of each row and "New from the playbook" are filled in epic 03).
- The composer while a box waits: the placeholder of the kind ("Or say which one in your own words" for `which-saved`; "Answer here, or pick an answer above" otherwise), and under it the waiting sentence of ticket 02, its count following the question in view.
- Text sent from the composer answers the question in view (L1): with more questions to come it is kept as that question's own answer and the box shows the next; on the last or only question it sends everything.
- Answered: the box is replaced by the bubble of answers on the person's side, at once and again after a reload. A waiting box still waits after a reload, on its first question with the suggested answers picked.
- Stop or a new turn: the question reads "Not answered", as today (L3).
- A resume that fails is told in place and the box stays, with its picks, to try again; a failure is never silent.
- A question asked inside a Plan step keeps showing under its step, drawn with the same box.

The earlier single-question drawing is removed where the box replaces it (`AssistantQuestionView` and the parts of `@helios/ui` nothing uses any more); no parallel path stays.

## Acceptance

1. A waiting ask with two questions shows one question, "1 of 2", and the composer line "The Assistant is waiting for your answer above · 1 of 2".
2. Picking a row and choosing the primary button shows the second question and "· 2 of 2" under the composer; no request to resume was sent yet.
3. The Previous question arrow shows the first question with the pick kept.
4. The last button sends one resume holding an answer for every question; the box is replaced by one bubble with every question and its answer.
5. With a box without a foot, picking a row sends the resume and the bubble shows the title of the box with the answer.
6. Typing in the composer and sending, on the first of two questions, moves the box to the second and sends nothing; on the last it sends all; the typed text shows in the bubble as written.
7. After a reload a waiting box is still waiting and an answered one is still the bubble.
8. Stop on a waiting box shows "Not answered".
9. When the resume is refused or the service does not answer, a notice says so and the box is still there with its picks.

## Constraints

- No custom CSS, no hand-made `<button>` or `<input>` in `apps/web`: a missing piece is fixed in `packages/ui`.
- Product texts are constants in one place; the question, the why, the answers and the foot of the last question are the Assistant's and are shown as received.
- Tests are of behaviour (what is sent, what is shown as text or role), never of looks, and never of the Assistant's wording.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation; never "chat".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any consumer's question or what happens after its answer (epics 03 and 05).
- The orb in the top bar and the tag in the list of conversations (`assistant-question-waiting-mark`).
- "You chose Publish" and the list of what changed (`conversation-turn-summary`, built).
- Changing an answer after it became a bubble; two boxes waiting in one conversation.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test`, `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
