# Ticket 02 · Inline question

Feature: `analysis-plans` · Epic: `04-plan-in-the-page` · Size: M · Depends on: `02-plan-in-the-service/03-ask-person-tool`, `04-plan-in-the-page/01-plan-card`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-plans/brief.md` (the fixed points on inline questions)
- `AGENTS.md` (rules 1, 2, 8, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md` "Walkthrough and why" point 9 and "States" (Waiting on the assistant); `docs/design/mockups/analysis/Workbook-Task.dc.html` (the question with its two buttons; the block row "Question in the chat" and the band "The assistant is asking about the Emergency row. Answer in the chat."; the copy here uses Conversation per row 42)
- `packages/ui/src/components/plan/plan.tsx` (`PlanQuestion`, `PlanQuestionActions`), `packages/ui/src/components/block/block.tsx`
- `apps/web/src/shell/AssistantConfirmation.tsx`, `AssistantComposer.tsx`, `apps/web/src/stores/assistant.ts` (`decide`, the typed-answer path), `assistant.turns.ts`, `apps/web/src/pages/analyses/BlockList.tsx` (row meta), `BlockDetail.tsx`, `apps/web/src/stores/analyses.ts`

## Requirement

A question from the Assistant is answered in the Conversation, and the block it is about says so in the page.

- The `question` event renders `PlanQuestion` inside the Plan card when a plan runs (under the asking step) or as its own card otherwise: the question text and, when options exist, one button per option (`PlanQuestionActions`); pressing one resumes the turn with that option as the answer. The composer reads "Waiting for your answer" and typed text resumes the turn with the text (the service does that; the web sends it as a turn as today). After the answer the question shows the chosen text in place of the buttons ("Answered: Keep them in") and the step goes on.
- When the question carries a `blockId` and the Editor shows that analysis: the block's row meta reads "Question in the Conversation" and, when the block is selected, a band at the top of the detail reads "The Assistant is asking about this block. Answer in the Conversation."; the block is selected when the question arrives (the page follows). Both vanish when the question is answered or the turn stops. On another page (Runs, Home) nothing is shown on blocks; the card alone carries the question.
- Tests: the question card with and without options, pressing an option resumes with it, the answered state, the row meta and the band present with `blockId` and absent after the answer.

## Acceptance

1. Given the Editor and the request "Propose a plan with confirm_plan with three steps of kind other: step 1 say A; step 2 use ask_person to ask 'Keep observation discharges?' with options Keep them in and Leave them out about block 2 (pass the id of block 2 as blockId); step 3 say the choice. After I approve do them with plan_step", when Approve plan is pressed, then within 90 s the card shows the question under step 2 with the buttons Keep them in and Leave them out and the composer "Waiting for your answer".
2. Given that, then block 2's row reads "Question in the Conversation", block 2 is selected and its detail shows the band "The Assistant is asking about this block. Answer in the Conversation."
3. Given Keep them in pressed, then the question reads "Answered: Keep them in", the row meta and the band vanish, and the plan finishes "3 of 3 done".
4. Given the same plan and the text "Leave them out" typed instead of a button, then the same outcome with "Answered: Leave them out".
5. Given a question asked outside a plan ("Use ask_person to ask me 'Tea or coffee?' with options Tea and Coffee"), then a question card with the two buttons appears alone, and pressing Tea answers it.

## Constraints

- No modal, no popover: the question lives in the card; the band is in the block detail.
- Vocabulary: "Question in the Conversation", "Answer in the Conversation"; never "chat".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Task strips on blocks (pending row 43).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (and `@helios/ui` if touched).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
