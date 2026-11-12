# Ticket 03 · Only the streaming turn re-renders

Feature: `web-responsiveness` · Epic: `01-conversation-stays-responsive` · Size: S · Depends on: `01-conversation-stays-responsive/01-ui-rich-text-incremental`

## Read first

- `AGENTS.md` (rules 2, 9, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/00-shell/brief.md`, Decision log v17
- `apps/web/src/shell/AssistantConversation.tsx` (72-121), `AssistantAnswerView.tsx` (51-58), `AssistantDock.tsx` (line 23)
- `apps/web/src/shell/AssistantAnswerView.test.tsx`, `AssistantDock.test.tsx`, `AssistantFollow.test.tsx`
- `apps/web/src/stores/assistant.ts` (`updateTurn` 264-270: untouched turns keep their object identity)
- GitHub issue #124

## Requirement

A text delta changes one turn, yet every turn of the Conversation renders again and its answer is processed again. When the ticket is done, a change to one turn re-renders that turn only: the turns whose data did not change do not render and their answers are not processed. What the person sees is identical.

## Acceptance

Each statement is covered by a test in `apps/web/src/shell/AssistantConversation.isolation.test.tsx` whose title is the quoted text.

1. "a delta on the last turn does not render the earlier turns": a Conversation of five turns; appending text to the fifth renders the answer view of turns one to four zero more times.
2. "a delta on the last turn processes only its answer": `RichText` is rendered once more for the fifth turn and not for the others.
3. "a new turn renders only itself": adding a sixth turn renders the five earlier ones zero more times.
4. The existing shell tests pass unchanged in their assertions.

## Constraints

- No markup or copy change; no change in `packages/ui`.
- The follow behaviour (Shell v17) is untouched.
- Tests count renders; none asserts elapsed time.
- Follow the existing structure of the workspace; no new dependency.

## Out of scope

- Batching of stream events (ticket 02), persistence (ticket 04), virtualising the Conversation.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
