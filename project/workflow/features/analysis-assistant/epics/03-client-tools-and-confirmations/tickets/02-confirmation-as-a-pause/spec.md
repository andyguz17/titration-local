# Ticket 02 · Confirmation as a pause

Feature: `analysis-assistant` · Epic: `03-client-tools-and-confirmations` · Size: M · Depends on: `03-client-tools-and-confirmations/01-client-tool-pause-and-resume`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decisions 6 and 7)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/src/conversation/tools/` (local tools convention), the pause and resume of ticket 01, `send-turn/`, `get-conversation/`
- `services/assistant/.agent/agents/assistant.md` (the plan rule of epic 01 ticket 05)
- `services/assistant/README.md`

## Requirement

`confirm_plan` is a local tool of the orchestrator; calling it pauses the turn until the person decides.

- Input `{ plan: string }`: one sentence, the whole plan of the request. Output after resume: `{ decision: "accept" | "reject" }`.
- Events: `tool.started` (name `confirm_plan`), then `confirm` `{ callId, plan }`, then `paused` `{ callId, reason: "confirmation" }`; the turn is `waiting` with `waitingFor` `{ callId, kind: "confirmation", plan }`.
- Resume with `{ callId, decision: "accept" | "reject", context }`; the stream continues with `tool.finished` carrying the decision. The step stores `decision` and when it was taken.
- Typed answers: a new `POST /turns` on a conversation whose latest turn waits on a confirmation does not abandon it when the new text, trimmed and lower-cased, is one of the accept words (`yes`, `y`, `ok`, `okay`, `sí`, `si`, `dale`, `go`, `accept`, `do it`) or the reject words (`no`, `cancel`, `reject`, `cancelar`, `stop`); then it resumes the waiting turn with that decision and the response is that turn's continued stream (the new text is not stored as a turn). Any other text abandons the waiting turn with the stored line "Not confirmed" and runs as a new turn. The word lists live in one file, `confirmation-words.ts`.
- Subagents never have `confirm_plan` (epic 01 ticket 04 strips it); only the orchestrator pauses for confirmation.
- The orchestrator file `assistant.md` already says: one plan per request, call `confirm_plan` once, do nothing that changes data before `accept`, on `reject` answer that nothing changed.

## Acceptance

1. Given a turn "Ask me for confirmation of this plan: say hello", when the stream is read, then it has `confirm` with `plan` containing "hello" and ends with `paused` `reason: "confirmation"`.
2. Given that turn, when resume is posted with `decision: "accept"`, then the stream continues with `tool.finished` whose result has `decision` `accept` and ends `answered`; the answer says hello.
3. Given the same, when resume is posted with `decision: "reject"`, then the answer says nothing changed and the step's `decision` is `reject`.
4. Given a waiting confirmation, when `POST /turns` with text "no" is sent, then the response is the continued stream of the waiting turn with `decision` `reject`, and `GET /conversations/:id` has no turn with text "no".
5. Given a waiting confirmation, when `POST /turns` with text "what time is it?" is sent, then the waiting turn is `abandoned` with the line "Not confirmed" and the new turn answers.
6. Given `GET /capabilities`, when it is read, then `confirm_plan` is a fixed tool of `assistant` and absent from `page-explainer`.

## Constraints

- A confirmation is never auto-accepted; no timeout.
- The plan text is stored with the step and shown by the web (ticket 03); never logged.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The card in the dock (ticket 03); which requests need a plan (the orchestrator's instructions, epic 01 ticket 05).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
