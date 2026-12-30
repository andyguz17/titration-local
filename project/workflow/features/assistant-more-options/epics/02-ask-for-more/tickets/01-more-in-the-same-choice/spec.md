# Ticket 01 · More in the same choice

Feature: `assistant-more-options` · Epic: `02-ask-for-more` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/02-analysis/assistant-more-options/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-more-options/brief.md` (decisions table and "The contract of a choice")
- `docs/decisions/0045-assistant-offers-options-inside-the-analysis.md`, `docs/decisions/0018-assistant-contract.md`
- `services/assistant/README.md` ("Offer options"), `services/assistant/src/conversation/tools/README.md`
- `services/assistant/src/conversation/tools/offer-options.ts`, `resume-turn/` (handler, request, `answer-not-accepted.error.ts`), `send-turn/turn-recorder.ts`, `turn.ts`, `infrastructure/strands-event-mapper.ts`, `assistant-event.ts` and their specs
- `services/assistant/.agent/agents/assistant.md`, `.agent/skills/product/analysis-page/SKILL.md`
- `services/assistant/test/capabilities.e2e-spec.ts`

## Requirement

Use case: ask for more options. A turn waiting on a choice of options can be resumed with a request for more: a sentence and the ids ticked at that moment. The Assistant receives the sentence, every option already shown in the choice (name, what it is best for, what it draws) and which are ticked, and offers a later set with `offer_options`. The turn waits again on the same choice, which now holds one set more, as "The contract of a choice" in the feature's brief says (`waitingFor.sets`, `waitingFor.chosen`, ids unique in the choice).

- The first offer of a choice is a choice with one set whose `asked` is `null`.
- When the Assistant has nothing new, the turn waits again with the same sets and its answer says so; no empty set is added.
- The request for more is recorded on the turn so the conversation can show it: the sentence, in order with the answers.
- Choosing, cancelling and typed words keep working on a choice with several sets: chosen ids may come from any set; ids of an option that is not possible are refused.
- No version of the analysis is made by a request for more.
- The Assistant's instructions say what a request for more is and that the answer says how many options are new. How it answers is its judgement; do not script sentences.
- ADR 0045 and the two READMEs describe the choice with several sets.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Resuming a waiting choice with `more` (a sentence and the ticked ids) ends with the turn `waiting` on kind `options`, `waitingFor.sets` one longer, the last set's `asked` equal to the sentence, and `waitingFor.chosen` equal to the ids sent.
2. The first set of any choice has `asked` `null`; every option id is unique across the sets.
3. A `more` with a blank sentence, or with a chosen id that is not in the choice, is refused with the error the service uses for an answer that is not accepted; the turn stays waiting unchanged.
4. After two sets, resuming with chosen ids from both sets is accepted and the Assistant receives the names of all of them.
5. The analysis has the same version before and after a request for more.
6. The stored turn lists the request for more with its sentence.
7. `services/assistant/README.md` names the request for more; ADR 0045 has a dated amendment describing sets.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"); every text the person reads is in plain words.
- Rule 12: the sentence is the person's text and may name clinical things; log ids and counts, never the sentence.
- The check of an offer (`offer-check.ts`) still runs on every set.
- Never repeat and not possible are other tickets; do not add them here.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Anything in `apps/web` or `packages/ui`.
- Calculations brought by an option (epic 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
