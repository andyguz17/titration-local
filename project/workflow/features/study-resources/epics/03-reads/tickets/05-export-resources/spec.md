# Ticket 05 · The export carries what was made and used and its moments

Feature: `study-resources` · Epic: `03-reads` · Size: S · Depends on: `03-reads/01-conversation-resources`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/brief.md`, sections "Contract" and "Decisions from the briefing"
- `docs/modules/13-study/study-resources/brief.md` (written by ticket `01-design-and-decisions/02-briefs-roadmap-adr`)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/README.md`, sections "Study record" and "Study"
- `docs/decisions/0052-*.md`
- `services/assistant/src/conversation/export-study-conversation/`

## Requirement

The export of a Conversation (JSON lines) gains, after the line of the Conversation and before the steps, one line per thing made or used (`type` `resource`, the fields of the read) and one per moment (`type` `moment`). The lines of the steps do not change.

## Acceptance

Observable statements; the validator checks them from the outside.

1. After the precondition the export has a line with `type` `resource` and `name` `study_check_export` and lines with `type` `moment`.
2. Every line is valid JSON.

## Constraints

- The first line stays the Conversation.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Flags in the export: ticket `05-open-flags/02-reads-carry-flags`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (`pnpm --filter @titration/assistant test`; database specs with `ASSISTANT_TEST_DATABASE_URL`).
- `pnpm --filter @titration/assistant check` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- READMEs touched by the change are true again (AGENTS.md rule 13).
- Nothing committed; the report lists the files touched.
