# Ticket 03 · Suggestions in a turn

Feature: `conversation-page` · Epic: `02-assistant-in-a-conversation` · Size: M · Depends on: `02-assistant-in-a-conversation/01-conversation-page-kind`

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` (feature brief) read with `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` (the row "Suggestions" of "Settled by logic")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/02-assistant-in-a-conversation/epic.md`, scenario S3 and "Notes for the tickets"
- `AGENTS.md` (rules 1, 2, 3, 4, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0018-assistant-contract.md` (the stream's events, the stored turn, the form of its dated "## Amendment" sections) and `docs/decisions/0020-assistant-skills-agents-and-client-tools.md` (local tools, what only the orchestrator has)
- `services/assistant/README.md` (the paragraphs on `POST /conversations/{id}/turns`, "Turn" and "Turn log", and `GET /capabilities`)
- `services/assistant/src/conversation/tools/README.md`, `tools/index.ts` (`localTools`, `localToolLabels`), `tools/ask-person.ts` and `tools/confirm-plan.ts` (the form of a local tool)
- `services/assistant/src/conversation/infrastructure/client-tools.ts`, `infrastructure/strands-event-mapper.ts`, `infrastructure/turn-observer.ts` (how what a tool did becomes an event of the turn)
- `services/assistant/src/conversation/assistant-event.ts`, `send-turn/turn-event.ts`, `send-turn/turn-recorder.ts`, `send-turn/turn-runner.ts`, `turn.ts` (`Turn`, `TurnSources`: the pattern of `sources`, sent at most once and stored on the turn)
- `services/assistant/src/conversation/conversation-store.ts`, `infrastructure/postgres-conversation-store.ts`, `services/assistant/migrations/0012_turn_plan.sql` (how a turn gained a column)
- `services/assistant/src/conversation/assistant-telemetry.ts` (`TurnRecord`), `infrastructure/logger-assistant-telemetry.ts`
- `services/assistant/.agent/agents/assistant.md` (its `tools:` list and where it says what the Assistant's tools are for)

## Requirement

A finished answer can carry up to three suggestions of what the person could ask next.

- The orchestrator has a local tool named `suggest_next`. It takes the texts of the suggestions and changes nothing in the product. Only the orchestrator has it; a subagent never does. It is listed in `GET /capabilities` with source `local`, read-only.
- The edge of the tool keeps the limits: at most three texts, each at most 80 characters after trimming and none empty. Texts beyond the third are dropped without an error. No text longer than 80 characters ever reaches the stream or the stored turn; say in the report how the tool treats one (refused so the Assistant can shorten it, or dropped).
- When the turn ends as `answered` and the tool left at least one text, the stream sends one `suggestions` event, `{"suggestions": [text, ...]}`, after the answer's `text` events and before `done`, at most once per turn (how repeated calls in one turn collapse follows what `sources` does; state it in the report). The stored turn carries the same texts in `suggestions`.
- Every turn of `GET /conversations/{id}` has `suggestions`, an array of strings, `[]` when there are none.
- A turn that pauses (a Plan to confirm, a question, a client tool) sends no `suggestions` event with that pause and stores `[]`; a turn that is stopped or fails stores `[]`. A turn that pauses and later ends as `answered` may carry the suggestions of its end.
- The Assistant decides whether to suggest and what. Its instructions (`services/assistant/.agent/agents/assistant.md`) say only that the tool exists, what it is for (what the person could ask next, shown under the answer and sent as their next message when picked) and its limits. No rule says when it must be called or how a suggestion is worded.
- The `assistant.turn` log line gains the count of suggestions of the turn; the texts are never logged.
- ADR 0018 gains a dated "## Amendment" section for the tool, the event and the turn field; `services/assistant/README.md` and `services/assistant/src/conversation/tools/README.md` say the same.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `GET /capabilities` lists a tool `suggest_next` with `source` `local` and `readOnly` `true`.
2. A turn asked from a conversation that ends with `done` carries at most one `suggestions` event; when present it comes after the last `text` event and before `done`, and its data is `{"suggestions": [...]}` with one to three strings, each of 1 to 80 characters.
3. `GET /conversations/<id>` shows the turn with `suggestions` equal to the texts of the event, in the same order, or `[]` when the stream carried no such event.
4. A turn in which the person asks to be told what they could ask next carries the event with one to three texts.
5. A stream that ends with `paused` carries no `suggestions` event, and the stored turn has `suggestions` `[]`.
6. A turn stopped with `POST /conversations/<id>/turns/<turnId>/stop` carries no `suggestions` event and is stored with `status` `stopped` and `suggestions` `[]`.
7. A call of the tool with more than three texts keeps the first three; no text over 80 characters reaches the event or the turn (tests of the service show both).
8. The `assistant.turn` log line of a turn carries the number of suggestions and none of their text (a test of the service shows it).

## Constraints

- `AGENTS.md` rule 9: Assistant, Conversation, Plan; never "chat". The tool's description speaks of what the person could ask next.
- `AGENTS.md` rule 11: the limits live at the edge of the tool; the tool holds no business logic; the recorder and the store only carry the result.
- `AGENTS.md` rule 12: the log carries ids and the count, never a suggestion's text (it may repeat what the person asked or what the data holds).
- `AGENTS.md` rule 20: tests that pinned the turn's shape are changed to the new one.
- The contract change and every consumer in the same change: the service, its unit and e2e tests, ADR 0018 (in place, dated) and the READMEs. The web client reads the event and the field in `04-the-whole-answer/01-suggestions-under-the-answer`; here the web is not changed and must keep building and ignoring an event it does not know (verify with `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test`).
- The migration is a new file with the next free number after the highest in `services/assistant/migrations/` when the ticket is implemented (other tickets of this epic add migrations too). It adds the turn's `suggestions`. An applied migration is never edited.
- Nothing is migrated or backfilled for stored turns: everything stored is wiped on deploy.
- Follow the pattern of `services/assistant/src/conversation/tools/` and `infrastructure/client-tools.ts`; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Showing suggestions under the last answer and sending one when picked: `01-ui-parts/03-suggestions` and `04-the-whole-answer/01-suggestions-under-the-answer`.
- When the Assistant suggests and how it words a suggestion: its judgement; nothing here scripts it.
- How links are written and the rule about what the data cannot answer: `02-assistant-in-a-conversation/04-prompt-links-and-limits`.
- Suggestions from playbooks: `conversation-playbook-questions`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `pnpm --filter @titration/assistant test` and `pnpm --filter @titration/assistant test:e2e` are green; `pnpm --filter @titration/web check` stays green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
