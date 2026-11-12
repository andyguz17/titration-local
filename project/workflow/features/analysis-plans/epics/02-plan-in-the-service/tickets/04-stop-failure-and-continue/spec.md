# Ticket 04 · Stop, failure and continue

Feature: `analysis-plans` · Epic: `02-plan-in-the-service` · Size: M · Depends on: `02-plan-in-the-service/02-plan-with-steps-and-progress`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-plans/brief.md` (decisions 6, 7, 8)
- `AGENTS.md` (rules 1, 2, 3, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/src/conversation/stop-turn/`, `running-turns.ts`, `send-turn/event-stream.ts` (`clientGone`), `send-turn/turn-runner.ts` (`storeUnfinished`), `resume-turn/`, `waiting-turn-closer.ts`, `infrastructure/postgres-conversation-store.ts`, `README.md` (Stop)
- `services/assistant/.agent/agents/assistant.md`
- `docs/decisions/0018-assistant-contract.md` (the amendment section)

## Requirement

A Plan that stops keeps what it did and can be continued; nothing runs hidden.

- Stopped state. When a turn with an accepted plan ends before the last step is done, the turn is `stopped` and its `plan` gains `reason` and `stoppedAt`: by `POST .../stop` → `reason: "stopped"`; by the client going away (`clientGone`) → `reason: "disconnected"`; by `plan_step failed` → `reason: "failed"` (the failed step keeps its `line`); by the harness failing → `reason: "failed"` with the step `line` set to the failure's one line. Steps `done` stay `done`; a step `running` or `asking` returns to `pending` (except a `failed` one). `GET` returns it.
- Stop while waiting. `POST .../stop` on a turn `waiting` on a question or a confirmation that belongs to a plan ends it the same way (`stopped`, reason `stopped`); a waiting one-sentence confirmation keeps today's behaviour.
- Continue. New route `POST /conversations/:id/turns/:turnId/continue` (SSE like a turn, body `{ context }`): allowed only when the turn is `stopped` with a plan that has a step not `done`; otherwise 409 `plan-not-continuable`. It creates a new turn with text "Continue the plan", whose `plan` is a copy (same name, same steps and statuses, `continuedFrom: <turnId>`), already approved (no `confirm_plan`), and runs the orchestrator with the instruction to re-read the analysis first when the Conversation is on one, then continue from the first step not `done` (a `failed` step is retried). Events and `plan_step` behave as in ticket 02; the stream ends `answered` or stops again.
- Orphans. On service start, every turn stored `pending` becomes `stopped`; if it has a plan, `reason: "restarted"`; the stored closing line is "The Assistant restarted". One log line per closed turn.
- `assistant.md`: on a failed tool inside a step, call `plan_step failed` with one line and end the turn; on "Continue the plan", re-read and resume without asking for approval again.
- ADR 0018 amended (same section style as the 2026-10-24 amendment): plan with steps in `confirm_plan`, `plan.step` and `question` events, the `continue` route, stopped reasons, orphan closing. README updated.
- Logging: stop, disconnect, failure and continue with ids and reason; never titles or lines.

## Acceptance

1. Given a plan with three steps waiting on a question at step 2, when `POST .../stop` is sent, then 200 and `GET` shows the turn `stopped`, `plan.reason` `stopped`, step 1 `done`, step 2 `pending`, step 3 `pending`.
2. Given that turn, when `POST .../continue` is sent, then the stream opens, step 2 asks its question again (`plan.step` asking, `question`, `paused`), and after the answer the new turn ends `answered` with all three steps `done` and `continuedFrom` set to the stopped turn.
3. Given a turn `answered` or a turn `stopped` whose plan has every step `done`, when `continue` is sent, then 409 `plan-not-continuable`.
4. Given a running plan whose step runs for several seconds, when the client closes the stream, then `GET` within two seconds shows the turn `stopped` with `plan.reason` `disconnected` and the running step `pending`.
5. Given a plan whose step 2 calls a tool that fails and the orchestrator reports `plan_step failed`, then `GET` shows the turn `stopped`, `plan.reason` `failed`, step 2 `failed` with a `line`.
6. Given a turn left `pending` in the database when the service starts, then after start `GET` shows it `stopped` with the closing line "The Assistant restarted".
7. Given `docs/decisions/0018-assistant-contract.md`, then it has an amendment dated 2026-10-25 naming `plan.step`, `question`, `continue` and the stopped reasons.

## Constraints

- Nothing keeps running after the stream ends (decision 8).
- No automatic continue; only the person's request.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Undoing what a plan did (decision 6); the Stopped line and Continue button in the dock (epic 04 ticket 01).

## Definition of done

- Tests for the new behaviour pass (unit tests for each reason, continue rules and orphan closing; e2e for `continue` 409) and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
