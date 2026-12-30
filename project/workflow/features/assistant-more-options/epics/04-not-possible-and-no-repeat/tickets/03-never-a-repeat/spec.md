# Ticket 03 · Never a repeat inside a choice

Feature: `assistant-more-options` · Epic: `04-not-possible-and-no-repeat` · Size: M · Depends on: `02-ask-for-more/01-more-in-the-same-choice`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/02-analysis/assistant-more-options/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-more-options/brief.md` (decisions table and "The contract of a choice")
- `docs/decisions/0045-assistant-offers-options-inside-the-analysis.md`, `docs/decisions/0018-assistant-contract.md`
- `services/assistant/README.md` ("Offer options"), `services/assistant/src/conversation/tools/README.md`
- `services/assistant/src/conversation/infrastructure/offer-check.ts` and `offer-check.spec.ts`
- `services/assistant/src/conversation/tools/offer-options.ts`

## Requirement

The check of an offer compares every option of a new set with every option already shown in the same choice, and with the others of its own set, outside the Assistant's judgement. A repeat is:

- the same name, ignoring case, spaces and punctuation; or
- the same drawing: what the option draws is the same once its formatting is set aside, with the same calculations.

An offer with a repeat is not shown; it goes back to the Assistant with the names that repeat, the way the check sends back an option that cannot be drawn. The Assistant's instructions say that a request for more never repeats what was shown. Options that are not possible are compared by name only.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A later set with an option named like one of the first set (for example "columns " against "Columns") is sent back and not shown.
2. A later set with a different name and the same drawing as an earlier option is sent back and not shown.
3. Two options of one set that repeat each other are sent back.
4. A set with no repeat passes.
5. The log line of a refused offer carries the conversation id and the count of repeats, not the names.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"); every text the person reads is in plain words.
- The comparison is exact and explainable (names and what is drawn); no similarity score, no model call.
- Rule 20: the tests state the rule (never a repeat), not the shape of the code.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Judging that two different charts say the same thing: that stays the Assistant's judgement.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
