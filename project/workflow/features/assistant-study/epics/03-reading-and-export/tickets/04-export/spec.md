# Ticket 04 · Export a Conversation as JSON lines

Feature: `assistant-study` · Epic: `03-reading-and-export` · Size: S · Depends on: `03-reading-and-export/03-read-question`

Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-study` (branch `feat/assistant-study`). Every path below is relative to it unless it is absolute.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 19, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/13-study/assistant-study/brief.md`
- `services/assistant/README.md`
- `src/exports/` (how a download is answered today)

## Requirement

`GET /study/conversations/{id}/export` downloads the Conversation as JSON lines: a first line that describes the Conversation, then one line per step of every question in order, each with the question it belongs to, its lane, its times and its content. The file is named after the Conversation's id and the date. Field names follow the OpenTelemetry GenAI conventions where one exists.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The answer has the content type `application/x-ndjson` and is offered as a download.
2. Every line is a JSON object by itself.
3. The number of step lines equals the steps the reads of its questions answer.

## Constraints

- The export is streamed, never built whole in memory.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Exporting a range of dates: an outside agent reads a range through the connector (epic 06).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests are deterministic and check structure, never wording the Assistant writes.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Log lines keep ids, counts and sizes; nothing of the record reaches a log, a trace or an error message.
- `services/assistant/README.md` says what changed in its contract.
- Nothing committed; the report lists the files touched.
