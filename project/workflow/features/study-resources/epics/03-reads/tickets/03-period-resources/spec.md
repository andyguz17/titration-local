# Ticket 03 · The read of the period gives the figures and the two lists of what was made and used

Feature: `study-resources` · Epic: `03-reads` · Size: M · Depends on: `03-reads/01-conversation-resources`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/brief.md`, sections "Contract" and "Decisions from the briefing"
- `docs/modules/13-study/study-resources/brief.md` (written by ticket `01-design-and-decisions/02-briefs-roadmap-adr`)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/README.md`, sections "Study record" and "Study"
- `docs/decisions/0052-*.md`
- `services/assistant/src/conversation/read-study-period/`

## Requirement

The read of the period gains `resources` (Contract, "Read of the period"): `figures` (`made`: things made in the period; `reuseShare`: share of uses that were of something already there; `neverUsed`; `madeAgain`: views made that repeat an existing one) and two lists, `made` (made by the Assistant in the period, the most used first) and `alreadyThere` (used in the period and not made in it, the most Conversations first). Each row: `kind`, `name`, `from` (for made: the day and the Conversation it was made in), `conversations`, `uses`, `seconds`, and `flag` when one of the rules of epic 04 flags it (null until then).

## Acceptance

Observable statements; the validator checks them from the outside.

1. After the precondition with `range=today`, `resources.made` holds `study_check_period` and `resources.figures.made` is 1 or more.
2. `resources.alreadyThere` holds at least one view with `conversations` 1 or more.
3. With the record empty the lists are empty and the figures are 0.

## Constraints

- The existing fields of the answer do not change.
- Whole lists, no cap.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The rules (epic 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (`pnpm --filter @titration/assistant test`; database specs with `ASSISTANT_TEST_DATABASE_URL`).
- `pnpm --filter @titration/assistant check` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- READMEs touched by the change are true again (AGENTS.md rule 13).
- Nothing committed; the report lists the files touched.
