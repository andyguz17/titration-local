# Ticket 01 · Plan card

Feature: `analysis-plans` · Epic: `04-plan-in-the-page` · Size: M · Depends on: `02-plan-in-the-service/04-stop-failure-and-continue`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-plans/brief.md` (decisions 4, 6, 7, 8)
- `AGENTS.md` (rules 1, 2, 8, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md` "Walkthrough and why" point 9; `docs/design/mockups/analysis/Create-Blank.dc.html` (the plan with steps, Approve plan) and `Workbook-Task.dc.html` (progress, "Block 6 · accepted" links, "Plan approved 10:02 · 3 of 6 done"); `docs/design/05-pending.md` rows 115, 119, 120
- `packages/ui/src/components/plan/plan.tsx` (`Plan`, `PlanStep`, `PlanStepIndicator`, `PlanStepTitle`, `PlanStepLink`, `PlanFooter`, `PlanProgress`, `PlanPause`, `PlanStop`, `TaskPlan`) and its fixture, stories and tests
- `apps/web/src/shell/AssistantConfirmation.tsx` (+ test), `AssistantActionLines.tsx`, `AssistantComposer.tsx`, `apps/web/src/stores/assistant.ts` (`decide`, `stop`), `assistant.turns.ts` (event folding), `assistant.types.ts`, `apps/web/src/services/assistant/assistant.contract.ts` and `index.ts` (`continue` from epic 02 ticket 04), `apps/web/src/pages/analyses/analysis-tools.ts` (`select_block`)

## Requirement

The confirmation card becomes the Plan card when the plan has steps; the dock follows the plan's life.

- `@helios/ui`: `Plan` loses `PlanPause` and `PlanStop` (pending row 119) and gains `PlanName` (the line "Name: <name>"), `PlanStopped` (the line "Stopped after step N of M · <reason>" or "Stopped at step N of M · <reason>" when the step failed, with a `Continue` button) and a `superseded` footer state. Fixture, stories and tests updated; the fidelity check passes.
- `apps/web`: a `confirm` with `steps` renders the Plan card: `PlanName` when a name is present, the plan sentence, the steps (indicator pending, title, kind in small text), and the actions Reject and Approve plan (one-sentence plans keep Reject and Accept as today). The composer reads "Waiting for your answer" while it waits. Approve plan and Reject call `decide` as today.
- After approval the card stays and follows the `plan.step` events: the footer "Plan approved HH:MM · N of M done" (local time), the step indicator running then done, the step's `line` under its title, and when the step has a `blockId` the title becomes a `PlanStepLink` that selects that block in the page (same effect as the `select_block` client tool). A `failed` step shows its line in the failure tone.
- Superseded: when a later turn of the same Conversation carries a `confirm`, every earlier `waiting`/`abandoned` card of that Conversation without a decision reads "Superseded" in the footer with no buttons; the service's line "Not confirmed" is not shown in that case (it is shown when no later plan exists).
- Stopped: when the turn is `stopped` and has a plan with a step not done, the card ends with `PlanStopped`: "Stopped after step N of M · stopped" (reasons map to words: stopped → "stopped", disconnected → "connection lost", failed → "step failed", restarted → "the Assistant restarted", moved → not shown, the hand-over of epic 03 ticket 02 is silent) and the Continue button, which calls `continue` and shows the new turn's card continuing (same steps, statuses carried over). The composer shows Send while a stopped plan waits for Continue.
- The page follows the step: on `plan.step` running or done with a `blockId`, the Editor selects that block (through the analyses store), so the person sees the block being worked on. The Editor re-reads the analysis after each done step (the existing re-read after write tools covers block creation; make sure a `plan.step` done triggers it too).
- Tests: the card for steps and for one sentence, approval footer and progress from events, the link selecting a block, Superseded, each stopped reason wording, Continue calling the service.

## Acceptance

1. Given the Editor and the request of scenario S1, then the card shows "Name: Demo", three steps, Reject and Approve plan, and the composer "Waiting for your answer".
2. Given Approve plan pressed, then the footer shows "Plan approved HH:MM" and the count rising to "3 of 3 done", each step with a line under it, and the composer back to Send.
3. Given a plan waiting and the text "change step 2 to say Z" typed, then the first card reads "Superseded" with no buttons and a second card lists a step containing "Z".
4. Given a plan with a slow step stopped with the composer's Stop, then the card reads "Stopped after step 1 of 2 · stopped" with step 1's line and a Continue button; Continue starts a new card whose step 2 runs and finishes.
5. Given a plan whose step 2 adds a block (through `titration_add_block`), then while step 2 is done the Editor has that block selected and the step's title is a link that selects it again after the person selects another block.
6. Given `pnpm --filter @helios/ui fidelity -- --all`, then the Plan stories pass.

## Constraints

- No Pause and no Stop in the card (decision 6); the composer's Stop is the only stop control.
- No modal; the card is in the Conversation.
- Vocabulary: "Plan", "Approve plan", "Reject", "Continue", "Superseded"; never "task", "chat".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The question in the card and the block's "Question in the Conversation" (ticket 02).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `test`, `pnpm --filter @titration/web check` and `test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
