# Ticket 03 · Places in the answer

Feature: `assistant-never-invent` · Epic: `01-where-i-looked` · Size: M · Depends on: `01-where-i-looked/01-places-tool-and-turn`, `01-where-i-looked/02-places-list-component`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/01-conversation/assistant-never-invent/brief.md` (Behaviour, States, Acceptance)
- `apps/web/src/shell/AssistantAnswerView.tsx` and its test, `AssistantConversation.tsx`, `src/stores/assistant.types.ts`, `assistant.turns.ts`, `src/services/assistant/assistant.contract.ts`

## Requirement

The web keeps the turn's places from the stream and from the Conversation read, and draws the list under the answer text, above the suggestions, using the `@helios/ui` component. A turn with no places shows nothing extra. A reopened Conversation shows the same list. Nothing opens on the right because of it.

## Acceptance

1. A turn that streams places shows the list under its answer while and after it finishes.
2. A Conversation read with a turn that has places shows the list; one without shows none.
3. The list sits between the answer and the suggestions, and the "Worked for N s" line is unchanged.
4. A failed or cancelled turn shows no list.

## Constraints

- No wording of the label is hard-coded outside the component
- Tests on structure (what renders), never wording of an answer or looks

## Out of scope

- Checking the rows; the written rule

## Definition of done

- `pnpm --filter @titration/web check` and `test` green
- No dead code, no TODOs; nothing committed; the report lists the files touched
