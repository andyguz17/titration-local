# Ticket 02 · One card per Plan

Feature: `plan-feedback` · Epic: `03-one-plan-card` · Size: M · Depends on: `02-trace-line/02-web-trace-for-every-turn`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/plan-feedback/brief.md` (request: issue #50)
- `AGENTS.md` (rules 1, 2, 9, 13)
- `.agents/skills/ui/SKILL.md`; `apps/web/README.md` ("Describe it and the Plan")
- `docs/design/modules/02-analysis/brief.md` walkthrough point 9; artboards `docs/design/mockups/analysis/Workbook-Task.dc.html`, `Plan-Done.dc.html`, `Plan-Stopped.dc.html`
- `docs/decisions/0018-assistant-contract.md` (Plan amendment: `POST …/continue` creates a new turn with `continuedFrom`; the hand-over)
- `apps/web/src/shell/AssistantConfirmation.tsx` (+ test: the `continuedFrom` case), `AssistantConversation.tsx`, `AssistantPlanSteps.tsx`, `AssistantTurnStatus.tsx`, `AssistantTrace.tsx` (epic 02)
- `apps/web/src/stores/assistant.plan.ts` (`continuedPlan`, `continuedTurnIds`, `withStoppedPlan`) (+ test), `assistant.handover.ts` (`withMovedPlan`) (+ test), `assistant.ts` (`continuePlan`, `stop`), `assistant.turns.ts`

## Requirement

A Plan is drawn once, on the card of the turn that proposed it, however many turns carry it on.

- A turn whose `plan.continuedFrom` is set (a Continue, or the automatic continuation after the hand-over) renders no Plan card, no question text ("Continue the plan" stays stored, never shown) and no planning trace of its own.
- The proposing turn's card reads the Plan of the last turn in its chain (follow `continuedFrom` links forward): step states and lines, the progress footer "Plan approved HH:MM · N of M done" (the original approval time), the inline question of the asking step with its buttons wired to the turn that asked, the stop footer "Stopped after step N of M · <reason>" with Continue from the last turn when it stopped (not when the reason is `moved`), and no stop footer once a later turn continues it.
- The execution trace under the card is the trace of every turn in the chain, in order, grouped by step (epic 02 ticket 03); it works while the last turn is pending.
- The continuing turn's answer text, proposal and failure status render after the card as the chain's closing part; a `TurnStatus` "Stopped" line is not drawn for a turn with a Plan (the card says it).
- `supersededTurnIds` and `continuedTurnIds` keep working; the hidden continuing turns do not count as cards.
- Tests: a chain of three turns renders one card with the last Plan's states; the question of a continuing turn shows in the card; Continue on the last stopped turn; the hand-over chain (`moved` then continued) shows one card and no stop footer; a plain stopped Plan still shows Stopped and Continue.

## Acceptance

1. Given a Plan stopped with the composer's Stop and then continued, then the Conversation shows exactly one Plan card, whose steps finish "M of M done".
2. Given Describe it approved on New analysis, then the Editor of the new analysis shows the Conversation with one Plan card running, no "Stopped" anywhere and no "Continue the plan" text.
3. Given `GET /conversations/:id`, then the continued turn exists with `plan.continuedFrom`, while the dock shows one card.
4. Given a page reload, then the single card still shows the chain's final state.

## Constraints

- No change in `services/assistant` or its contract.
- Vocabulary: Plan, Approve plan, Continue, Superseded; never "chat".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The immediate feedback after Approve (ticket 03) and the asking state's spinner rules (ticket 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
