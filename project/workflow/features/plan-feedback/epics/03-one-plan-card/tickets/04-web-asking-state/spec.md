# Ticket 04 · The asking state

Feature: `plan-feedback` · Epic: `03-one-plan-card` · Size: S · Depends on: `03-one-plan-card/02-web-one-card-per-plan`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/plan-feedback/brief.md`
- `AGENTS.md` (rules 1, 2, 9, 13)
- Artboard `docs/design/mockups/analysis/Plan-Asking.dc.html` (triangle on the step, the inline question with two buttons, footer "Plan approved 13:02 · 2 of 5 done · waiting for your answer", the line under the card "Waiting for your answer" with no spinner, composer Send, the block row "Question in the Conversation")
- `apps/web/src/shell/AssistantConfirmation.tsx` (`ProgressFooter`), `AssistantPlanSteps.tsx`, `AssistantQuestionView.tsx`, `AssistantComposer.tsx`, `AssistantTrace.tsx`, `trace.ts`; `apps/web/src/stores/assistant.question.ts` (+ test)

## Requirement

While a Plan waits for the person's answer, nothing spins and every part says so.

- The asking step shows the triangle (as today) and the inline question with its option buttons; no step shows a spinner while any step is `asking`.
- The progress footer appends " · waiting for your answer" while a step asks.
- The execution trace is not working: no spinner; its head reads "Waiting for your answer" (not italic, not a live line) until the answer is given, then it works again with the live text.
- The composer shows Send (no Stop) and the placeholder "Waiting for your answer", as decided in `analysis-plans` (decision 6) and already built; this ticket makes sure the trace and the card agree with it.
- After the answer, the step returns to running with the spinner and the footer drops the suffix.
- Tests: footer suffix, trace head text while asking, no spinner in the card while asking, back to running after the answer.

## Acceptance

1. Given a Plan whose step asks a question, then the card shows the triangle and the question with two buttons, the footer ends "waiting for your answer", the line under the card reads "Waiting for your answer" without a spinner, no spinner is on screen in the dock, and the composer shows Send.
2. Given the person clicks an option, then within a second the step spins again, the footer loses the suffix and the line under the card shows a spinner with a live text.

## Constraints

- No change in `services/assistant`.
- Vocabulary: "waiting for your answer" as the design writes it.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The page side ("Question in the Conversation" on the block row): built in `analysis-plans`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
