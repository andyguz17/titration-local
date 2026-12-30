# Ticket 01 · The read of a Conversation lists what it made and used and the moments in order

Feature: `study-resources` · Epic: `03-reads` · Size: M · Depends on: `02-record-resources/02-record-resource-moments`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/brief.md`, sections "Contract" and "Decisions from the briefing"
- `docs/modules/13-study/study-resources/brief.md` (written by ticket `01-design-and-decisions/02-briefs-roadmap-adr`)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/README.md`, sections "Study record" and "Study"
- `docs/decisions/0052-*.md`
- `services/assistant/src/conversation/read-study-conversation/` and `services/assistant/src/conversation/study-reader.ts`, `infrastructure/postgres-study-reader.ts`
- `services/assistant/src/conversation/delete-conversations/delete-conversations.handler.ts`

## Requirement

The read of one Conversation gains `resources` and `moments` (Contract, "Read of a Conversation"). `resources`: one entry per thing, with `key`, `kind`, `name`, `language` for a calculation, `origin` (`made-here` or `already-there`), `from` (question it was made in, or `product`, `playbook` and its name, `assistant` and the date, or `unknown`), `uses`, `failed`, `neverUsed` (made here and nothing later reads or uses it), `questions` (the numbers it was touched in), `seconds` (calls counted once), and `definition` (the text and the moment it is from) when the record has it. Made here first, then already there, each in the order first touched. `moments`: every moment in order, with `question`, `step`, `verb`, `kind`, `name`, `note`, `seconds`, `failed` and the keys of the things it touches. A Conversation that touched nothing answers both as empty lists. A deleted Conversation answers the same as before it was deleted.

## Acceptance

Observable statements; the validator checks them from the outside.

1. After the precondition the answer has a resource `study_check_conv` with `origin` `made-here` and at least one resource with `origin` `already-there` and `uses` 1 or more.
2. Each moment has `question` and `step` that exist in the read of that question.
3. A Conversation with one question answered with no tool has `resources: []` and `moments: []`.
4. After the person deletes the Conversation in the web, the same request answers the same `resources`.

## Constraints

- The existing fields of the answer do not change.
- The Study connector answers the same new fields (it calls the same handler).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Flags (epic 05).
- The web.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (`pnpm --filter @titration/assistant test`; database specs with `ASSISTANT_TEST_DATABASE_URL`).
- `pnpm --filter @titration/assistant check` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- READMEs touched by the change are true again (AGENTS.md rule 13).
- Nothing committed; the report lists the files touched.
