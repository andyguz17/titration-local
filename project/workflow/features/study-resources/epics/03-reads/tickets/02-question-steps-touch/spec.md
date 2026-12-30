# Ticket 02 · The steps of a question say what they touched

Feature: `study-resources` · Epic: `03-reads` · Size: S · Depends on: `02-record-resources/02-record-resource-moments`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/brief.md`, sections "Contract" and "Decisions from the briefing"
- `docs/modules/13-study/study-resources/brief.md` (written by ticket `01-design-and-decisions/02-briefs-roadmap-adr`)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/README.md`, sections "Study record" and "Study"
- `docs/decisions/0052-*.md`
- `services/assistant/src/conversation/read-study-question/`

## Requirement

Each step of the read of a question gains `touched`: the moments of that step (verb, kind, name, origin, key, and `moment` as its place among the moments of that thing in the Conversation, with their count). A step that touched nothing has an empty list.

## Acceptance

Observable statements; the validator checks them from the outside.

1. After the precondition, the step in which the view was made has `touched` with `verb` `made` and `name` `study_check_step`.
2. A step in which the Assistant only thinks has `touched: []`.

## Constraints

- The existing fields of a step do not change.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The web.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (`pnpm --filter @titration/assistant test`; database specs with `ASSISTANT_TEST_DATABASE_URL`).
- `pnpm --filter @titration/assistant check` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- READMEs touched by the change are true again (AGENTS.md rule 13).
- Nothing committed; the report lists the files touched.
