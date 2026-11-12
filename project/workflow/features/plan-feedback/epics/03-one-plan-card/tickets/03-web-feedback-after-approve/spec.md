# Ticket 03 · Feedback the moment a Plan is approved

Feature: `plan-feedback` · Epic: `03-one-plan-card` · Size: S · Depends on: `03-one-plan-card/02-web-one-card-per-plan`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/plan-feedback/brief.md` (request: issue #39)
- `AGENTS.md` (rules 1, 2, 9, 13)
- Artboard `docs/design/mockups/analysis/Workbook-Task.dc.html` (the running card) and the proposal frame "P2 Right after Approve plan" recorded in the Analysis brief Decision log 2026-11-03
- `apps/web/src/stores/assistant.ts` (`decide`, `continuePlan`), `assistant.plan.ts` (`withApprovedPlan`, `continuedPlan`) (+ tests), `assistant.handover.ts` (+ test), `apps/web/src/shell/AssistantTrace.tsx`, `trace.ts`

## Requirement

Something moves the instant the person approves or continues a Plan, and the hand-over is silent.

- `withApprovedPlan` marks the first step `running` (not `pending`) and the execution trace shows its working line at once with the live text "Starting step 1…" until the first event of the resumed turn arrives; the same on Continue for the first step not done ("Starting step n…").
- During the hand-over from New analysis to the Editor the card keeps the spinner on the current step and the live text reads "Opening <analysis name>…"; the stopped line is never shown for a `moved` reason (already the case) and the trace shows no "Stopped".
- When the service's first `plan.step` event arrives, it overrides the optimistic state; when the resumed turn fails before any event, the card shows the failure as today (stop footer with "step failed" or the turn's failure line) and the spinner stops.
- Tests: step 1 running right after `withApprovedPlan`; live text "Starting step 1…" with no events; override by the first event; the hand-over text; failure clears the spinner.

## Acceptance

1. Given Approve plan pressed, when a snapshot is taken within one second, then step 1 shows a spinner, the footer reads "… · 0 of M done" and the line under the card reads "Starting step 1…" with a spinner.
2. Given Continue pressed on a stopped Plan, then the first step not done spins at once and the line reads "Starting step n…".
3. Given Describe it approved, then no snapshot during the hand-over shows "Stopped" or an idle card without a spinner.

## Constraints

- No change in `services/assistant`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The asking state (ticket 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
