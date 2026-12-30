# Ticket 02 · Adding keeps the calculations of what was chosen

Feature: `assistant-more-options` · Epic: `03-new-calculations` · Size: M · Depends on: `03-new-calculations/01-options-bring-calculations`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/02-analysis/assistant-more-options/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-more-options/brief.md` (decisions table and "The contract of a choice")
- `docs/decisions/0045-assistant-offers-options-inside-the-analysis.md`, `docs/decisions/0018-assistant-contract.md`
- `services/assistant/README.md` ("Offer options"), `services/assistant/src/conversation/tools/README.md`
- `services/assistant/src/conversation/resume-turn/resume-turn.handler.ts`, `tools/offer-options.ts` (`recordedAnswerOf`)
- how the chosen options become the next version today (ADR 0045, points on what follows a choice)

## Requirement

When the person adds options, the calculations those options brought become calculations of the analysis in the version the choice makes, so the page of that version draws them from the analysis like any other. Calculations of options that were not chosen, of any set, are not kept anywhere. Cancel keeps none.

- Two chosen options that brought the same calculation keep it once.
- The added drawing shows the same numbers the option showed.
- The Assistant is told which calculations came with the chosen options, so it does not write them again.

## Acceptance

Observable statements; the validator checks them from the outside.

1. After adding one option that brought a calculation, the next version's Source names that calculation and the page draws the option's chart with the same numbers.
2. The calculations of the options not chosen are not in Source.
3. After Cancel the version and the calculations are those before the offer.
4. Running the analysis again (its Run control) draws the added chart from the kept calculation.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"); every text the person reads is in plain words.
- One version per choice, as today.
- Rule 12 as in ticket 01.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Changing how a version is made.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
- Council 2026-12-14: rows of offered options not chosen are removed (by the request ids the offer holds) when the choice ends by add or Cancel; see ticket 01 Constraints and council/2026-12-14-option-calculations.md.
