# Ticket 01 · Places tool and turn

Feature: `assistant-never-invent` · Epic: `01-where-i-looked` · Size: L · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/01-conversation/assistant-never-invent/brief.md` (Contracts and data, Acceptance)
- `services/assistant/.agent/README.md` (Contribute: no prompt text in TypeScript, 150 lines)
- `services/assistant/src/conversation/tools/suggest-next.ts` and `suggest-next.spec.ts` (the template), `tools/index.ts`, `turn.ts`, `assistant-event.ts`, `send-turn/turn-event.ts`, `send-turn/turn-recorder.ts`, `infrastructure/strands-event-mapper.ts`, `infrastructure/postgres-conversation-store.ts`, `migrations/0025_turn_suggestions.sql`
- `apps/web/src/services/assistant/assistant.contract.ts`

## Requirement

The Assistant can give the places it read as a list through a tool named `where_i_looked`. Each item has a `place` (a name in plain words) and a `note` (one line saying what it has and what it lacks). The list is sent to the browser as an event of the turn, kept with the turn (migration 0028, same pattern as the suggestions) and returned with the turn when the Conversation is read, so a reopened Conversation has it. The tool is in the Assistant's tool list (`agents/assistant.md` frontmatter) and in `tool-choice`'s list of tools by area, with a description of when to use it: after reading, when the data lacks all or part of what was asked. The tool never checks the rows against what was read and never forces the Assistant to call it.

## Acceptance

1. Calling the tool with one or more items produces one event of the turn carrying them in order; calling it with none produces no event.
2. A completed turn that used the tool returns the list in the Conversation read; a turn that did not returns an empty list.
3. The browser contract types the field (`placesLooked`: list of `{place, note}`) on the turn record and the stream event, and its client test covers both.
4. Nothing is logged except counts and ids (no place or note text).
5. The migration is additive; existing turns read as an empty list.
6. The tool's description contains no example wording of an answer.

## Constraints

- No prompt text in TypeScript beyond the tool's own description, as the other tools do
- Text fields are plain strings, trimmed, non-empty, with a length limit set by the tool's schema like `suggest_next` does, not a count limit on items
- Vocabulary: Assistant, Conversation (AGENTS.md rule 9)
- Follow `suggest_next` for the shape; do not add a pattern or dependency

## Out of scope

- Any check of the rows against what was read, any check of answers
- Drawing the list (tickets 02 and 03); the written rule (epic 02)

## Definition of done

- Tests: tool spec, recorder, mapper, store round trip, contract test; existing ones still pass
- `pnpm --filter @titration/assistant check` and `test`, `pnpm --filter @titration/web check` and `test` green
- No dead code, no TODOs, no comments that repeat the code
- Nothing committed; the report lists the files touched
