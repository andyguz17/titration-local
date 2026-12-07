# Ticket 01 · Suggestions under the answer

Feature: `conversation-page` · Epic: `04-the-whole-answer` · Size: S · Depends on: `01-ui-parts/03-suggestions`, `02-assistant-in-a-conversation/03-suggestions-in-a-turn`, `03-start-and-conversation-page/04-conversation-page`

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` ("Behaviour", The answer; scenario S2)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` ("Settled by logic": Suggestions) and `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/04-the-whole-answer/epic.md` (scenario S1, "Notes for the tickets")
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Composition", "Checks")
- `docs/design/modules/01-conversation/brief.md` ("Patterns fixed here": Shape of an answer)
- `docs/design/mockups/conversation-first/project/Quick-Fact.dc.html` and `Cannot-Answer.dc.html` (the group under the answer, `cv-next` with its `cv-q` buttons)
- `docs/decisions/0018-assistant-contract.md`, the amendment written by `02-assistant-in-a-conversation/03-suggestions-in-a-turn` (the `suggestions` event and the `suggestions` field of a turn)
- `apps/web/src/services/assistant/assistant.contract.ts` (`TurnEvent`, `TurnRecord`), `apps/web/src/services/assistant/index.ts`
- `apps/web/src/stores/assistant.turns.ts` (`applyTurnEvent`, `turnOfRecord`), `apps/web/src/stores/assistant.types.ts`, `apps/web/src/stores/assistant.ts` (`ask`)
- The conversation page built by `03-start-and-conversation-page/04-conversation-page` in `apps/web/src/pages/conversation/`, and the suggestions part of `@helios/ui` built by `01-ui-parts/03-suggestions`
- `apps/web/README.md` ("Layers", "Rules", "Stores")

## Requirement

On the conversation page, the suggestions the Assistant gave when it closed its answer show under that answer, in the group "You could ask next": at most three, each one a button with the suggestion's text.

They are read from both places the service gives them: the `suggestions` event of a turn that is streaming, and the `suggestions` field of a turn read from the service (a conversation opened from Recent or after a reload).

They show only under the last turn of the conversation, and only when that turn is answered. No group shows under an earlier answer, while the Assistant works, under a turn that is stopped, failed or waiting (a Plan, a question, a confirmation), when the last turn carries no suggestions, or while a message waits to be sent.

Picking a suggestion asks it: its text is sent as the person's next question in the same conversation, through the same `ask` the composer uses. The earlier answer's group leaves as soon as the new question is in the thread.

## Acceptance

1. After a question is answered and the Assistant gave suggestions, the group "You could ask next" shows under that answer with between one and three buttons, each reading one suggestion.
2. Reloading the page, or opening the conversation from Recent, shows the same group with the same texts under the last answer.
3. Pressing a suggestion adds a question with exactly that text at the end of the thread and the Assistant starts working on it; nothing is put in the composer.
4. From the moment the new question is in the thread, the group of the earlier answer is not shown; when the new answer ends, only its own suggestions (if any) show, under it.
5. A conversation with several answers never shows more than one group "You could ask next".
6. An answered last turn with no suggestions shows no group and no empty heading; a last turn that is stopped, failed or waiting shows none; no group shows while a message waits (unit tests cover these cases).
7. A turn that carries more than three suggestions shows the first three (unit test).

## Constraints

- Compose the suggestions part of `@helios/ui` (`01-ui-parts/03-suggestions`); no hand-rolled markup, no new styles in the app.
- The copy "You could ask next" is the part's; do not add any other text (rule 10).
- The contract types follow ADR 0018's amendment exactly; the web adds nothing the service does not send. `assistant.contract.ts` gains the event and the turn field, `assistant.turns.ts` applies them.
- A pick calls the same `ask` as the composer, with the conversation page's context; no second sending path, and no command is attached to it.
- Layer rules of `apps/web/README.md` hold (`apps/web/src/shell/boundary.test.ts`): pages read stores and never call the HTTP client, services never import React, only `shell/` imports `react-router`.
- Vocabulary (rule 9): the Assistant, a conversation; never "chat".
- Tests guard the rules (rule 20): only under the last answered turn, at most three, a pick sends its text. Not markup.
- `apps/web/README.md` says where suggestions come from and when they show (rule 13).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The suggestions part itself (`01-ui-parts/03-suggestions`) and the service's `suggest_next` tool, event and column (`02-assistant-in-a-conversation/03-suggestions-in-a-turn`).
- Whether and what the Assistant suggests: its judgement, never scripted.
- Hiding the group while a message waits needs the queue of `04-the-whole-answer/03-queue-and-send-now`; this ticket shows the group by the turn's state, and that ticket adds the waiting condition if it lands second (whichever lands second makes acceptance 6 whole).
- The questions of installed playbooks on Start (`conversation-playbook-questions`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing new is logged; no question or suggestion text reaches a log.
- Nothing committed; the report lists the files touched.
