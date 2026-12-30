# Ticket 01 · What is typed continues the choice

Feature: `assistant-options-carousel` · Epic: `04-more-options` · Size: L · Depends on: `02-options-in-conversation/02-box-in-conversation`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20, 21)
- `docs/modules/02-analysis/assistant-options-carousel/brief.md` (the decided behaviour; every text the product draws is under Behaviour)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-carousel/brief.md` (decisions table)
- `.agents/skills/backend/SKILL.md`, `services/assistant/README.md`, `services/assistant/src/conversation/tools/README.md`
- `docs/decisions/0045-assistant-offers-options-inside-the-analysis.md` (the amendment of 2026-12-14: sets, the request for more, typed words as an answer), `docs/decisions/0018-assistant-contract.md`
- `services/assistant/src/conversation/tools/offer-options.ts` and its spec (the results the model reads back, the notes)
- `services/assistant/src/conversation/send-turn/send-turn.handler.ts` (`typedAnswer`), `send-turn/turn-recorder.ts` (`continuationOf`, `waitingForOptions`), `resume-turn/resume-turn.handler.ts` (`isOptionsAnswer`, `moreProblemOf`, `shownBy`), `confirmation.ts`, `turn.ts`, `infrastructure/client-tools.ts`, and their specs
- `services/assistant/.agent/skills/product/analysis-options/SKILL.md`, `.agent/agents/assistant.md`
- `apps/web/src/services/assistant/assistant.contract.ts`, `apps/web/src/stores/assistant.ts` (`consume`, `resumeAnswerOf`, `answerOffer`), `assistant.offer.ts`

## Requirement

While a choice of options waits, what the person types in the composer is the only way to ask for more options, and it continues the choice.

- **The ticks travel.** A message sent while a choice waits carries the ids the person has ticked. The service refuses, with a stable error, ids that are not options of that choice or that are options that are not possible, as it does today for a request for more.
- **The Assistant decides** whether the words choose ("the second one") or ask for other options. It reads back the words, what was ticked and every option already shown. Its guidance says what each of the two means, with no script of what to say.
- **A choice in words** is answered as today: the options it understood are added as one version and the choice ends.
- **A request for more** continues the same choice: the Assistant offers again and the service records the new options as one more set of that choice, with the words as what was asked and the ticks kept. The rules of today hold: ids never reused, never a repeat of an option already shown, an offer with nothing new is allowed here and leaves the choice as it was, an option the data cannot support is offered as not possible.
- **Removed.** The answer "more" with its sentence, from the contract, the web and the service, with its tests: nothing sends it once the field is gone. The line "More options asked: …" loses its source; the person's message is the record.
- ADR 0045 is amended in place.
- Logs: one structured line when a typed message continues a choice (conversation id, turn id, call id, count of ticked ids), with no text of the person.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A message typed while a choice waits reaches the tool with the words, the ticked ids and the options already shown (spec of the service).
2. A second offer after typed words is recorded as one more set of the same choice with the earlier sets and the ticks kept (spec).
3. A typed message that carries a ticked id that is not an option of the choice is refused with a stable error code (spec).
4. The contract has no answer of the kind "more": the string `more:` with a `sentence` appears in no contract file of the web or the service.
5. Live: with one option ticked, typing a request for other options ends with the choice still waiting, more options than before, and the tick still there.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"). Every text the person reads is the one the feature brief gives, word for word.
- The boards are followed strictly for layout, controls, states and the texts the product draws; the drawings, the names of the options and the Assistant's sentences on them are examples (rule 21). Never style, force or test the inside of a drawing.
- No test of looks: no assertion on colours, borders, shadows or class names.
- No mocked data, no examples and no magic strings in product code; reuse what exists.
- No timer or threshold to hide a loader.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- A contract and all its consumers change in one change, tests included; the old path is removed.
- The Assistant is told what is true, never what it cannot do or what used to exist.
- A test of the Assistant depends on structure, never on its prose.

## Out of scope

- How the box looks while the Assistant works and when it comes back (ticket 02); this ticket leaves the web sending the ticks and reading the sets.
- The Assistant's wording.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
