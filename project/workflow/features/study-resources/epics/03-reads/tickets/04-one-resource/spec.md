# Ticket 04 · The read of one view or calculation across Conversations

Feature: `study-resources` · Epic: `03-reads` · Size: M · Depends on: `03-reads/03-period-resources`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/brief.md`, sections "Contract" and "Decisions from the briefing"
- `docs/modules/13-study/study-resources/brief.md` (written by ticket `01-design-and-decisions/02-briefs-roadmap-adr`)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/README.md`, sections "Study record" and "Study"
- `docs/decisions/0052-*.md`
- `services/assistant/src/conversation/read-study-period/` (the shape of a read with a range)

## Requirement

A new read, `GET /study/resources/:kind/:name?range=` (Contract, "Read of one view or calculation"), answers for one thing in the period: `kind`, `name`, `origin` and `from`, `figures` (`conversations` and the total of Conversations of the period, `uses`, `failed`, `readBy`: how many calculations and SQL queries read it, `seconds`), `days` (uses and failed per day), `ways` (queried directly, used through a calculation, its definition read), `readBy` (each calculation or SQL query that read it, where that one comes from, Conversations and runs), `madeAgain` (views made that repeat it, with when, how many of its columns and uses) and `conversations` (each Conversation that used it, what was done there in counts, uses, failed, seconds; the most uses first). An unknown thing answers 404. The Study connector gets the same read as the tool `study_get_resource`.

## Acceptance

Observable statements; the validator checks them from the outside.

1. After the precondition, the read of the already-there view the Conversation used answers `figures.conversations` 1 or more and lists that Conversation.
2. `GET /study/resources/view/none?range=today` answers 404.
3. `days` has one entry per day of the range.

## Constraints

- Same ranges as the period read.
- Organization scoping as the other Study reads have it.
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
