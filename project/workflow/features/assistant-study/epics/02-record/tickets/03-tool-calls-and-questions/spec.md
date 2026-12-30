# Ticket 03 · Tools, questions and agents are recorded

Feature: `assistant-study` · Epic: `02-record` · Size: M · Depends on: `02-record/01-record-store`

Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-study` (branch `feat/assistant-study`). Every path below is relative to it unless it is absolute.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 19, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/13-study/assistant-study/brief.md`
- `services/assistant/README.md`
- `src/conversation/infrastructure/turn-observer.ts:70-157` (tool calls and the unwrapping of an agent's progress)
- `src/conversation/send-turn/turn-runner.ts:217-464`, `resume-turn/resume-turn.handler.ts:230`, `waiting-turn-closer.ts:105` (where a turn starts, pauses, resumes and ends)
- `src/conversation/infrastructure/page-check.ts` and `harness-agent-factory.ts:275` (the check of a page it wrote)

## Requirement

Record each tool call with its input, its result and its error, for every source (the tool service, client tools answered by the page, built-in tools, the check of a page), with the request it followed. Record the question itself: what the person asked or did (a message, a command, an answer to a question of the Assistant), when it started, each pause waiting for the person or the page and its resume, when it ended, how (answered, stopped by the person, failed, no answer written) and the answer the person saw. A question that pauses and resumes is one question in the record.

## Acceptance

Observable statements; the validator checks them from the outside.

1. After a question that uses a tool, the record holds that call with the input sent and the result returned.
2. A call that fails is recorded with its error and marked failed.
3. A question answered after the Assistant asked the person something is one question, with the wait recorded apart from the time worked.
4. A question that ends with no text to the person is recorded as ended with no answer.

## Constraints

- The record is the one place that holds content (the new ADR). The content-free tests of telemetry and tracing keep passing unchanged: `src/telemetry/content-free-tracing.spec.ts`, `content-free-span-processor.spec.ts`, `telemetry-lines.spec.ts`, `jsonl-assistant-telemetry.spec.ts`.
- The time waiting for the person is never counted as time worked.
- A result is stored as returned, up to 200,000 characters; beyond that the head and the tail are kept and the cut is marked with the number of characters left out.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Deleting a Conversation (ticket 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests are deterministic and check structure, never wording the Assistant writes.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Log lines keep ids, counts and sizes; nothing of the record reaches a log, a trace or an error message.
- `services/assistant/README.md` says what changed in its contract.
- Nothing committed; the report lists the files touched.
