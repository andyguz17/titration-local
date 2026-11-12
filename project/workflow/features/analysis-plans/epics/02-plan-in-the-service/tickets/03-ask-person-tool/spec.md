# Ticket 03 · Ask person tool

Feature: `analysis-plans` · Epic: `02-plan-in-the-service` · Size: M · Depends on: `02-plan-in-the-service/02-plan-with-steps-and-progress`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-plans/brief.md` (the fixed points on inline questions)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/src/conversation/tools/confirm-plan.ts` and `confirmation.ts` (the pause pattern), `confirmation-words.ts`, `waiting-turn-closer.ts`, `resume-turn/` (request validation), `README.md` (Confirmations)
- `services/assistant/.agent/agents/assistant.md`, `.agent/skills/tool-choice/SKILL.md`
- `docs/design/mockups/analysis/Workbook-Task.dc.html` (the question with "Leave them out" and "Keep them in")

## Requirement

The Assistant can ask the person one question and wait for the answer, inside a Plan or outside it.

- New local tool `ask_person` for the orchestrator only, input `{ question: string, options?: string[], blockId?: string }`: `question` one paragraph at most 500 characters; `options` 2 to 4 short labels when present; `blockId` the block the question is about when there is one.
- Calling it pauses the turn: events `tool.started` (`ask_person`), `question { callId, question, options?, blockId? }`, `paused { callId, reason: "question" }`; the turn is `waiting` with `waitingFor { callId, kind: "question", question, options?, blockId? }`. When a plan is running, the current step's status becomes `asking` (a fourth status next to pending, running, done, failed) and keeps `blockId`; `plan.step` is emitted with `asking`.
- Resume with `{ callId, answer: string, context }`: the stream continues with `tool.finished` carrying `{ answer }`; the step returns to `running`; the tool result to the model is the answer text.
- Typed text while the latest turn waits on a question: `POST /turns` resumes that turn with the text as the answer, whatever the text (no word list), and the response is the continued stream; the text is not stored as a turn. The question is never abandoned by typing; Stop still ends it (ticket 04).
- `assistant.md`: ask with `ask_person` only when a step cannot continue without the person; give options when the choice is between a few things; after the answer, continue the step; never ask twice in a row.
- `GET /capabilities`: `ask_person` fixed on `assistant`, absent elsewhere. README and `tools/README.md` updated.
- Logging: the pause and the resume with ids and whether options were given; never the question or the answer.

## Acceptance

1. Given a turn on Home "Use ask_person to ask me 'Tea or coffee?' with options Tea and Coffee, then answer with my choice", when the stream is read, then it has `question` with `"options":["Tea","Coffee"]` and ends `paused` with reason `question`; `GET` shows the turn `waiting` with `waitingFor.kind` `question`.
2. Given that turn, when resume is posted with `answer` "Tea", then the stream continues with `tool.finished` carrying `"answer":"Tea"`, ends `answered`, and the answer text contains "Tea".
3. Given a waiting question, when `POST /turns` with text "Coffee, please" is sent, then the response is the continued stream of the waiting turn with `"answer":"Coffee, please"` and `GET` has no turn with that text.
4. Given a plan with three steps whose step 2 asks a question, then while waiting `GET` shows `plan.steps[1].status` `asking` and after the answer the plan finishes with all steps `done`.
5. Given `GET /capabilities`, then `ask_person` is a fixed tool of `assistant` only.
6. Given a resume with an empty `answer`, then 400 with a validation error and the turn stays waiting.

## Constraints

- No timeout on a question; no automatic answer.
- Question and answer are stored with the step and shown by the web; never logged.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The card in the dock and the block row (epic 04 ticket 02); stopping a waiting question (ticket 04).

## Definition of done

- Tests for the new behaviour pass (unit tests with the fake harness; e2e for the typed answer) and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
