# Ticket 01 · Read a period

Feature: `assistant-study` · Epic: `03-reading-and-export` · Size: M · Depends on: `02-record/02-model-requests`, `02-record/03-tool-calls-and-questions`

Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-study` (branch `feat/assistant-study`). Every path below is relative to it unless it is absolute.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 19, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/13-study/assistant-study/brief.md`
- `services/assistant/README.md`
- `src/conversation/list-conversations/` (the model of a read slice: controller, handler, query)
- `src/conversation/infrastructure/organization-clock.ts` (the Organization's time zone, for days)
- `docs/design/modules/13-study/brief.md`, the screen Study

## Requirement

`GET /study/period?range=today|7d|30d` answers what the screen Study draws: the figures of the period, each with its value per day (Conversations, questions, questions where something failed, the usual wait, which is the median); every question of the period in the order asked, with its day, its wait, whether something failed, and its Conversation's id and title; and the Conversations of the period, each with its Organization, its person, when it started, its number of questions, the size of its context at each request, its size at the end, and whether the person deleted it. It reads every Organization of the installation and takes no identity headers (ADR 0052). With the record off it answers 409 `study_record_off`.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `GET http://localhost:3300/study/period?range=7d` answers 200 with `figures`, `questions` and `conversations`.
2. A question asked a minute ago is in `questions` and its Conversation in `conversations`.
3. A range other than the three answers 400 `invalid_range`.
4. The wait of a question leaves out the time it waited for the person.

## Constraints

- Days are the Organization's days, not UTC days.
- The shapes are written in `services/assistant/README.md`, in a section "Study".
- No content of the record is in this answer beyond titles and what the person asked.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Insights and flags (epic 04).
- Pagination: the period is one answer; the screen draws it virtualized.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests are deterministic and check structure, never wording the Assistant writes.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Log lines keep ids, counts and sizes; nothing of the record reaches a log, a trace or an error message.
- `services/assistant/README.md` says what changed in its contract.
- Nothing committed; the report lists the files touched.
