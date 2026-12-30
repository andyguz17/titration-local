# Ticket 02 · Not possible, said after looking at the data

Feature: `assistant-more-options` · Epic: `04-not-possible-and-no-repeat` · Size: M · Depends on: `03-new-calculations/01-options-bring-calculations`, `04-not-possible-and-no-repeat/01-ui-option-not-possible`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/02-analysis/assistant-more-options/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-more-options/brief.md` (decisions table and "The contract of a choice")
- `docs/decisions/0045-assistant-offers-options-inside-the-analysis.md`, `docs/decisions/0018-assistant-contract.md`
- `services/assistant/README.md` ("Offer options"), `services/assistant/src/conversation/tools/README.md`
- `services/assistant/src/conversation/tools/offer-options.ts`, `infrastructure/offer-check.ts`, `resume-turn/` and their specs
- `services/assistant/.agent/agents/assistant.md`, `.agent/skills/product/analysis-page/SKILL.md`
- `apps/web/src/services/assistant/assistant.contract.ts`, `apps/web/src/artifact-frame/frame/offer-block.tsx`, `offer-source.ts`
- `docs/modules/02-analysis/assistant-never-invent/brief.md` (out of scope here; do not build it)

## Requirement

Use case: offer an option as not possible. In a set, the Assistant may include an option that the person's data cannot support: it carries a name and the reason in plain words (what the data does not have and, when there is one, how it can be had), and nothing to draw (`notPossible` in "The contract of a choice").

- The Assistant says an option is not possible only after looking at the data it can reach (the views of the Organization); its instructions say so, and that such an option is offered instead of drawing with invented numbers. How it words the reason and the answer is its judgement.
- The service refuses an option that is both not possible and carries something to draw or a calculation, and one that is not possible with an empty reason.
- A set needs at least one option; it may be made only of options that are not possible.
- Ids of options that are not possible are refused in a choice and in the `chosen` of a request for more.
- The check of an offer does not draw such an option; the web passes it to the block's form of ticket 01 and never draws it in the frame.
- The Assistant's answer for the set names what it could not draw and why.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A set with one option that is not possible reaches the web with `notPossible` holding the reason and without anything to draw; the block shows it faded with the reason.
2. Resuming with the id of an option that is not possible is refused and the turn stays waiting.
3. An offer where an option is not possible and also has a drawing is sent back to the Assistant and not shown.
4. After a request for something the data does not hold, no option on the new page shows a number for it.
5. Unit tests cover the three refusals and the set made only of options that are not possible.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"); every text the person reads is in plain words.
- Rule 12: the reason is product text, not data; still never log it with identifiers of people.
- Do not script the Assistant's sentences (no fixed reason texts in code); the small line "Not possible with your data" belongs to the block.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Where the Assistant looked and saying it (`assistant-never-invent`).
- A task to ask for the field.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
