# Ticket 02 · The box leaves and returns with every option

Feature: `assistant-options-carousel` · Epic: `04-more-options` · Size: M · Depends on: `04-more-options/01-words-continue-the-choice`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20, 21)
- `docs/modules/02-analysis/assistant-options-carousel/brief.md` (the decided behaviour; every text the product draws is under Behaviour)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-carousel/brief.md` (decisions table)
- `.agents/skills/ui/SKILL.md`, `apps/web/README.md`
- `apps/web/src/shell/AssistantConversation.tsx`, `AssistantOfferAnswers.tsx`, the component of ticket 02-options-in-conversation/02
- `apps/web/src/stores/assistant.ts`, `assistant.offer.ts`, `assistant.turns.ts` (the steps of a turn and the work line)
- Boards `Options-More-Drawing.dc.html` (A43), `Options-More.dc.html` (A21), `Options-Not-Possible.dc.html` (A33)

## Requirement

What the person sees when they write while a choice waits.

- **Their message** shows as any message of theirs. There is no line "More options asked".
- **While the Assistant works** the box is not shown, and the full size, if open, closes. The work line is the usual one; from the moment the Assistant is preparing more options of the same choice it reads "Drawing more options".
- **When the choice waits again** the box is the last thing in the conversation, after the Assistant's new sentence, with every option of the choice: the earlier ones first in their order, then the new ones, the options that are not possible last. The first new option is in view. The ticks are as they were. The head counts all of them ("5 of 8").
- **Nothing new, or the request failed:** the box comes back as it was, the same option in view as before, with the Assistant's sentence.
- **A choice in words:** the box does not come back; what follows is what follows a choice today.
- Each turn of the choice keeps its own sentence in the conversation; only the last one carries the box.

## Acceptance

Observable statements; the validator checks them from the outside.

1. After a typed request for more, while the turn works, no box "Options for the analysis" is in the conversation.
2. When the choice waits again there is exactly one box in the conversation, it is the last thing in it, and its head counts every option of the choice.
3. The option in view when it returns is one that was not in the box before, when the Assistant offered something new.
4. A tick made before asking is still there when the box returns.
5. The conversation never shows the text "More options asked".
6. An option that is not possible is the last one, shows "Not possible with your data" and its reason, has a disabled tick box and no eye, and is not counted in "Add all N" (unit test with such an option; live when the Assistant offers one).

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"). Every text the person reads is the one the feature brief gives, word for word.
- The boards are followed strictly for layout, controls, states and the texts the product draws; the drawings, the names of the options and the Assistant's sentences on them are examples (rule 21). Never style, force or test the inside of a drawing.
- No test of looks: no assertion on colours, borders, shadows or class names.
- No mocked data, no examples and no magic strings in product code; reuse what exists.
- No timer or threshold to hide a loader.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The service (ticket 01).
- The Assistant's wording.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
