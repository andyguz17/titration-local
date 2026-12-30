# Ticket 02 · The reads list flags with the rules and say who found each

Feature: `study-resources` · Epic: `05-open-flags` · Size: M · Depends on: `05-open-flags/01-flag-store-and-actions`, `04-resource-rules/01-three-rules`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/brief.md`, sections "Contract" and "Decisions from the briefing"
- `docs/modules/13-study/study-resources/brief.md` (written by ticket `01-design-and-decisions/02-briefs-roadmap-adr`)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/README.md`, sections "Study record" and "Study"
- `docs/decisions/0052-*.md`
- `services/assistant/src/conversation/study-insights/`, `read-study-period/`, `read-study-conversation/`, `read-study-question/`, `export-study-conversation/`

## Requirement

Every read that lists insights lists flags with them, in one list (Contract, "What needs attention"). Each entry says `foundBy` (`rule`, `agent` or `person`), and for the last two the `name`, when it was left, the `note` and the `id` to remove it. In the period: one entry per kind found in the period, ordered urgent, watch, note and then by Conversations touched; a kind with nothing in the period is not listed, also a rule; a kind left by an agent and by a person shows the one that left most. The period also answers `reviewed`: how many Conversations of the period an agent marked reviewed, of how many, and when the last. The Conversation and the question answer their flags with the place they are on. The rows of the Conversations of the period carry the kinds flagged in them. The export gains one line per flag (`type` `flag`).

## Acceptance

Observable statements; the validator checks them from the outside.

1. After leaving a flag of kind "Check reads" on the Conversation, the period read lists that kind with `foundBy` `person` and the Conversation read lists the flag with its note and `id`.
2. A rule with no question flagged in the period is not in the list of the period.
3. After removing the flag the reads no longer list it.
4. After marking the Conversation reviewed, `reviewed.count` of the period is 1 or more.

## Constraints

- The fields the insights have today stay; `foundBy` is added to them as `rule`.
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
