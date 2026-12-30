# Ticket 04 · The period, and Conversations the person deletes

Feature: `assistant-study` · Epic: `02-record` · Size: M · Depends on: `02-record/01-record-store`

Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-study` (branch `feat/assistant-study`). Every path below is relative to it unless it is absolute.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 19, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/13-study/assistant-study/brief.md`
- `services/assistant/README.md`
- `src/conversation/documents/document-removal-worker.ts:10-45` (the pattern of a periodic job)
- `src/conversation/delete-conversations/` and `postgres-conversation-store.ts:177-183, 477-483` (what deleting a Conversation removes today)

## Requirement

A job deletes every question of the record that ended more than the retention period ago, with its requests and calls; it runs at start and once an hour, never two passes at once. Deleting a Conversation does not delete its record: its questions are marked as deleted by the person, with the time, and stay until the period ends.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A question older than the period is gone after a pass of the job; a newer one stays.
2. After a person deletes a Conversation, its questions are still in the record, marked deleted by the person.
3. The job logs one line per pass with the number deleted and no content.

## Constraints

- The record is the one place that holds content (the new ADR). The content-free tests of telemetry and tracing keep passing unchanged: `src/telemetry/content-free-tracing.spec.ts`, `content-free-span-processor.spec.ts`, `telemetry-lines.spec.ts`, `jsonl-assistant-telemetry.spec.ts`.
- The job does nothing when the record is off.
- No change to what deleting a Conversation removes from the Conversation's own tables.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A control on a screen to delete from the record.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests are deterministic and check structure, never wording the Assistant writes.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Log lines keep ids, counts and sizes; nothing of the record reaches a log, a trace or an error message.
- `services/assistant/README.md` says what changed in its contract.
- Nothing committed; the report lists the files touched.
