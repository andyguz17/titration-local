# Ticket 01 · A stand-alone Question before the Plan

Feature: `conversation-order-and-scroll` · Epic: `02-question-in-order` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `apps/web/README.md` (sections "Assistant dock", stores and boundary rules)
- `docs/design/modules/02-analysis/brief.md`, walkthrough point 9; `docs/design/modules/00-shell/brief.md`, S4l and States › Loading
- `.claude/workflow/features/conversation-order-and-scroll/brief.md`, decisions 1, 3 and 4; the proposal canvas artboards `Question-Waiting`, `Question-Answered`, `Question-Answered-Running` (sources: `proposal.py` in the feature folder, functions `b_waiting`, `b_answered_plan`, `b_answered_running`)
- `apps/web/src/shell/AssistantConversation.tsx` (the fixed order of a turn: question, documents, trace above, `AssistantConfirmation`, trace below, `TurnOutcome` with `AssistantQuestions`, proposed change, answer, status)
- `apps/web/src/shell/AssistantQuestionView.tsx` (`AssistantQuestions`, `QuestionBody`, `questionsOfPlanStep`), `apps/web/src/shell/AssistantTrace.tsx` and `trace.ts` (`traceParts`, `chainTraceParts`, `WAITING_FOR_ANSWER`, `isAsking`), `apps/web/src/shell/AssistantConfirmation.tsx`
- `apps/web/src/stores/assistant.question.ts`, `assistant.plan.ts` (`CONFIRM_PLAN`), `assistant.types.ts` (`StoredStep`, `Turn`)
- Tests to extend: `apps/web/src/shell/AssistantQuestionView.test.tsx`, `AssistantTrace.test.tsx`, `trace.test.tsx`, `AssistantConfirmation.test.tsx`, `apps/web/src/stores/assistant.question.test.ts`

## Requirement

A turn of the Conversation draws its stand-alone Questions (ask_person steps without `planStep`) in the order they happened relative to the Plan card, using the order of `turn.steps` as it already is: a Question whose step comes before the `confirm_plan` step is drawn before the Plan card and before the trace line that sits above the card; one whose step comes after is drawn after the card and its trace below, where `TurnOutcome` draws it today. A turn without a Plan draws them where they are today (before the proposed change, the answer and the status).

While a stand-alone Question waits (turn status `waiting`, `waitingFor.kind === "question"`, no `planStep`):

- the Question card is the last element of the turn: no proposed change, answer, status line or Plan card is drawn under it (the Plan has not been proposed yet in this case; if the service ever proposes a Plan and then asks a stand-alone question, the card still comes last, after the Plan card and its trace);
- the trace line above reads "Waiting for your answer" (`WAITING_FOR_ANSWER`) with no spinner, the same way the trace below reads it when a Plan step asks today;
- the composer placeholder reads "Waiting for your answer" (already the case; keep it).

When the Plan is proposed after the answer, the trace line above the card covers every step before the `confirm_plan` step, the ask_person step included ("Asking you a question" stays the label of that step in the opened trace, as today).

The visible order of a turn with steps `[tool, ask_person(answered), tool, confirm_plan]` whose Plan waits for approval is therefore: person's question, documents, trace line ("Worked for N s · k steps"), the Question (its answered rendering is ticket 02; here it may still be the card with "Answered: …"), the Plan card with Reject / Approve plan. After approval: the same, then the trace below with the live line, then the closing answer and status when the Plan ends.

The store does not change its shape: no new field on the turn, no new event, no timestamp. The order is derived in the view (or in a small pure helper beside `trace.ts`) from the index of each ask_person step and the index of the confirm_plan step.

## Acceptance

1. Given a turn with steps `[tool, ask_person(no planStep, answered), tool, confirm_plan]` and a Plan waiting for approval, when the Conversation renders it, then the Question text appears in the DOM before the Plan card (`Approve plan` button) and the trace line "Worked for …" appears before the Question text.
2. Given a turn with steps `[confirm_plan, …, ask_person(no planStep)]` (a stand-alone question after the Plan), when it renders, then the Question appears after the Plan card and after its trace below.
3. Given a turn whose last step is a stand-alone ask_person step with options and the turn status is `waiting` with `waitingFor.kind === "question"`, when it renders, then the Question card with its buttons is the last element of the turn's container (no status line, answer or Plan card after it), the dock contains no spinner and the trace line above reads "Waiting for your answer".
4. Given a turn whose stand-alone question waits inside a Plan step (`planStep` set), when it renders, then nothing changes against today: the question sits under its step inside the Plan card and the trace below reads "Waiting for your answer".
5. The web tests of the files listed above still pass, with new tests for 1–4.
6. On the running stack, scenario S1 and the order part of S2 of the epic hold: after the answer, the Plan card is drawn below the Question.

## Constraints

- Only `@helios/ui` parts; no raw HTML elements, no hex colours; `pnpm --filter @titration/web check` green.
- Vocabulary: Assistant, Conversation, Plan, Question; never "chat".
- Do not touch `services/assistant` or the contract types in `assistant.contract.ts`.
- Questions with `planStep` keep their rendering in `AssistantPlanSteps.tsx`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The answered look of the Question (frame, choices, "Answered:" label): ticket 02.
- "Stopped · not answered": ticket 02.
- Scrolling and the Conversation following the newest line: feature `frame-scroll` (issue #37).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
