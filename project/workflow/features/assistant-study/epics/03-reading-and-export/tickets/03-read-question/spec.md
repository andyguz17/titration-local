# Ticket 03 · Read one question step by step

Feature: `assistant-study` · Epic: `03-reading-and-export` · Size: M · Depends on: `03-reading-and-export/01-read-period`

Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-study` (branch `feat/assistant-study`). Every path below is relative to it unless it is absolute.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 19, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/13-study/assistant-study/brief.md`
- `services/assistant/README.md`
- `docs/design/modules/13-study/brief.md`, the screen of one question

## Requirement

`GET /study/conversations/{id}/questions/{questionId}` answers what the screen of one question draws: what was asked and by whom; its figures (the wait, the times it stopped to think, the tools used and how many failed, tokens in and out); and its steps in order of time. A step is either the Assistant thinking (a request) or a tool. Each has its lane (the Assistant, tools, or the name of an agent it handed work to), when it started from the start of the question, how long it took and whether it failed, and its content: what it thought just before, what it sent and what came back. The answer names the position of the question in its Conversation and the ids of the one before and after.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The steps are ordered by start and none overlaps another of its lane.
2. A tool that failed has its error as what came back and is marked failed.
3. A step with no thinking returned says so with an empty thinking, not a missing field.
4. An unknown question answers 404.

## Constraints

- Content is returned as stored; nothing is summarized by a model.
- The shapes are written in `services/assistant/README.md`, section "Study".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The insight of the question (epic 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests are deterministic and check structure, never wording the Assistant writes.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Log lines keep ids, counts and sizes; nothing of the record reaches a log, a trace or an error message.
- `services/assistant/README.md` says what changed in its contract.
- Nothing committed; the report lists the files touched.
