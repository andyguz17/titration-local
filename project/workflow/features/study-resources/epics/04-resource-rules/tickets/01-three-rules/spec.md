# Ticket 01 · Made what was there, made and never used, ran the same again

Feature: `study-resources` · Epic: `04-resource-rules` · Size: M · Depends on: `03-reads/03-period-resources`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/brief.md`, sections "Contract" and "Decisions from the briefing"
- `docs/modules/13-study/study-resources/brief.md` (written by ticket `01-design-and-decisions/02-briefs-roadmap-adr`)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/README.md`, sections "Study record" and "Study"
- `docs/decisions/0052-*.md`
- `services/assistant/src/conversation/study-insights/` (the six rules, their sentences and their specs)

## Requirement

Three rules join the six, with the same shape (chip, title, what it found, cost, the sentence of the rule) and urgency Note: `made-what-was-there` ("Made what was there"): a view is made whose tool answer says it repeats an existing one; `made-never-used` ("Made, never used"): a view or a calculation is made and no later moment of the Conversation reads or uses it; `ran-the-same-again` ("Ran the same again"): a calculation is run twice with the same values, no write of it in between, and the second run did not answer from the stored result. They show in the read of the period (with the Conversations they touch), of the Conversation (with the stop to go to and, for the first two, the key of the thing) and of the question, and fill `flag` of the rows of ticket `03-reads/03-period-resources`. Sentences follow the boards: "Made a view and never used it", "Same as <name>", "Never used", "Ran the same again".

## Acceptance

Observable statements; the validator checks them from the outside.

1. After the precondition, if the view `study_check_rules` was not used after it was made, the read of the Conversation has an insight of kind `made-never-used` naming it, and the period read lists the Conversation under that insight.
2. Unit specs cover each rule with a record that fires it and one that does not.

## Constraints

- Fixed rules only, never a model (ADR 0052).
- A rule never fails a read.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Flags by agents or by hand (epic 05).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (`pnpm --filter @titration/assistant test`; database specs with `ASSISTANT_TEST_DATABASE_URL`).
- `pnpm --filter @titration/assistant check` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- READMEs touched by the change are true again (AGENTS.md rule 13).
- Nothing committed; the report lists the files touched.
