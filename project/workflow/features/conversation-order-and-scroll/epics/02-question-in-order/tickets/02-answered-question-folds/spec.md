# Ticket 02 · The answered Question folds into the Conversation

Feature: `conversation-order-and-scroll` · Epic: `02-question-in-order` · Size: S · Depends on: `02-question-in-order/01-question-before-plan`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md` (Composition: Assistant parts `AssistantTurn*`, `AssistantQuestion`, `AssistantAnswer*`; a gap is fixed in `packages/ui` with its fidelity test)
- `apps/web/README.md`, section "Assistant dock" (to be updated by this ticket)
- `.claude/workflow/features/conversation-order-and-scroll/brief.md`, decisions 1 and 4; proposal canvas artboards `Question-Answered`, `Question-Answered-Running` (Analysis) and `Assistant-Question` (Shell): the question as an Assistant paragraph, the answer as the person's line, "Stopped · not answered" as the status line
- `apps/web/src/shell/AssistantQuestionView.tsx` (`answeredLine`, `NOT_ANSWERED`, `QuestionBody`, `AssistantQuestions`), `apps/web/src/shell/AssistantTurnStatus.tsx`, `apps/web/src/shell/AssistantAnswerView.tsx`
- `packages/ui/src/components/assistant-panel/assistant-turn.tsx` (`AssistantQuestion`, the person's line) and `proposal/proposal.tsx`
- Tests: `apps/web/src/shell/AssistantQuestionView.test.tsx`, `AssistantTurnStatus.test.tsx`, `apps/web/src/stores/assistant.question.test.ts`

## Requirement

A stand-alone Question (no `planStep`) that has an answer is no longer drawn as a card. In its place, where ticket 01 puts it:

- the question text as an Assistant paragraph, with the same type and colour as answer text (`AssistantAnswer*` parts or the plain paragraph those parts use);
- the answer as the person's line, drawn with the same part that draws the person's question at the top of a turn (`AssistantQuestion` in `@helios/ui`): accent left border, semibold;
- no frame, no choices, no "Answered:" prefix, no "Question" head.

While the Question waits, the card keeps today's look (Proposal frame, head "Question", the question inside the question part with its choice buttons); the placement and the waiting label are ticket 01.

A turn that ended without the answer (status `stopped`, `failed` or `abandoned`, and the stand-alone ask_person step has no answer) draws the question text as the Assistant paragraph above, no buttons, and the turn's status line reads `Stopped · not answered` when the turn stopped; a failed turn keeps its failure line ("Failed · …") and the question paragraph above it; the muted "Not answered" text inside the card disappears with the card.

Questions inside a Plan step (`planStep` set) keep their rendering in `AssistantPlanSteps.tsx`, including the "Answered: …" line there, which the Analysis design draws (A26 and brief point 9).

`apps/web/README.md`, section "Assistant dock": rewrite the sentence that describes the order within a turn so it tells the truth after epic 02: question, documents, the trace line, then the pieces in the order they happened, a stand-alone Question drawn where it was asked (a waiting card, last in its turn; answered, an exchange of two lines), the Plan card, its trace line, and the answer and status when the turn ends.

## Acceptance

1. Given a turn with a stand-alone ask_person step whose `answer` is `"Keep them in"`, when it renders, then the dock shows the question text once as plain text, the text `Keep them in` once, drawn with the same element kind as the person's question of the turn, and no element with the text `Answered:`, no button `Keep them in`, no `Question` head.
2. Given the same step without an answer and the turn status `waiting` with `waitingFor.kind === "question"`, when it renders, then the card with its head `Question` and the two buttons is shown (unchanged).
3. Given the same step without an answer and the turn status `stopped`, when it renders, then the question text is shown once as plain text, no buttons, and the status line reads `Stopped · not answered`; with status `failed`, the status line is the failure line and no `Not answered` text appears anywhere.
4. Given a Plan step with `planStep` set and an answered question, when it renders, then the line `Answered: Keep them in` under the step is unchanged.
5. `apps/web/README.md` "Assistant dock" describes the order of ticket 01 and this ticket and no longer says that lines after a question are always drawn after the Plan card.
6. On the running stack, scenarios S2, S3 and S4 of the epic hold.

## Constraints

- Only `@helios/ui` parts; no raw HTML elements, no hex colours; the no-raw-element grep of the `ui` skill stays clean.
- The person's answer line uses the same part as the person's question (one style for what the person said).
- Vocabulary: Assistant, Conversation, Plan, Question; never "chat".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The order of the pieces (ticket 01). Scrolling: feature `frame-scroll` (issue #37).
- Any change to the service or the contract.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
