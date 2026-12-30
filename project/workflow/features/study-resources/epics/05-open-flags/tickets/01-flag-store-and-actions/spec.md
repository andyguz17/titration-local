# Ticket 01 · Leave a flag, remove a flag, mark a Conversation reviewed

Feature: `study-resources` · Epic: `05-open-flags` · Size: M · Depends on: `03-reads/01-conversation-resources`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/brief.md`, sections "Contract" and "Decisions from the briefing"
- `docs/modules/13-study/study-resources/brief.md` (written by ticket `01-design-and-decisions/02-briefs-roadmap-adr`)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/README.md`, sections "Study record" and "Study"
- `docs/decisions/0052-*.md`
- `services/assistant/src/conversation/` (how a command with its handler and controller is laid out)

## Requirement

Three actions on the Assistant service (Contract, "Flags"): Flag in Study (`POST /study/flags`: the Conversation, optionally the question and the step, optionally the key of a thing; `kind`: 1 to 80 characters in the person's or the agent's words; `urgency`: `urgent`, `watch` or `note`; `note`: why, up to 600 characters; `by`: `person` or `agent` with a name) answers 201 with the flag and its `id`; Remove a flag (`DELETE /study/flags/:id`) answers 204, or 404 when there is none; Mark a Conversation reviewed (`POST /study/reviews`: the Conversation, `by`, an optional summary) answers 201. A flag on a Conversation, question or step that the record does not hold answers 404; a body that breaks the limits answers 400. Flags and reviews live in the database of the Assistant, start with the Organization, follow the retention of the record and stay when the person deletes the Conversation. Kinds are compared ignoring case and outer spaces, so the same words are one kind.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `POST /study/flags` with a valid body answers 201 and an `id`; the same with `urgency` `high` answers 400; with an unknown Conversation answers 404.
2. `DELETE /study/flags/<id>` answers 204, and 404 the second time.
3. `POST /study/reviews` answers 201.

## Constraints

- No model call anywhere.
- Open like the Study reads until authentication exists; the name in `by` is what the caller declares.
- The note and the kind are content: never written to logs.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Showing flags in the reads (ticket 02).
- The connector tools (ticket 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (`pnpm --filter @titration/assistant test`; database specs with `ASSISTANT_TEST_DATABASE_URL`).
- `pnpm --filter @titration/assistant check` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- READMEs touched by the change are true again (AGENTS.md rule 13).
- Nothing committed; the report lists the files touched.
