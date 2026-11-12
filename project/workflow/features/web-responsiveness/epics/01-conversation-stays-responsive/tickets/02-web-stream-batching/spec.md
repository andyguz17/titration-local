# Ticket 02 · Stream events are applied once per frame

Feature: `web-responsiveness` · Epic: `01-conversation-stays-responsive` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 2, 3, 9, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/0018-assistant-contract.md` (lines 27-42, the turn stream)
- `docs/decisions/0013-web-app-architecture.md`
- `docs/design/modules/00-shell/brief.md`, Decision log v14, v15, v17
- `apps/web/src/stores/assistant.ts` (`updateTurn` 264-270, `pump` 401-417, `drive` 463-475, `stopTurnLocally` 301)
- `apps/web/src/stores/assistant.turns.ts` (reducers, lines 76 and 127-131)
- `apps/web/src/services/http/client.ts` (206-223) and `sse.ts` (30-55)
- `apps/web/src/shell/useFollowEnd.ts` and `AssistantFollow.test.tsx`
- `apps/web/src/stores/assistant.test.ts` and `assistant.plan.test.ts:34` (the `events(...list)` fake stream)
- GitHub issue #124

## Requirement

The stream consumer applies one store update per stream event and never yields to the browser, so a fast stream starves rendering. When the ticket is done, `text` and `thinking` deltas that arrive between two animation frames are folded into the turn and applied with one store update on the next frame, and the consumer lets the browser draw between batches. Every other event (tool calls, Plan, Question, done, error) keeps its order relative to the text around it: pending deltas are applied before it. Stop, failure and the end of the stream flush what is pending at once, so no text is lost and Stop is not delayed by a frame queue. The final state of a turn is identical to today's for any sequence of events.

## Acceptance

Each statement is covered by a test in `apps/web/src/stores/assistant.batching.test.ts` whose title is the quoted text.

1. "many deltas in one frame make one store update": 200 `text` deltas delivered before a frame fires produce exactly one change of the Conversation in the store, and the answer is their concatenation.
2. "the final turn equals the unbatched result": for the event sequences already used in `assistant.test.ts` and `assistant.plan.test.ts`, the final turn deep-equals the turn obtained by reducing the events one by one.
3. "a tool event keeps its place among the text": deltas, a tool event, deltas → the text before the tool event is in the turn when the tool event is applied.
4. "Stop flushes pending text and ends at once": deltas pending, then Stop before any frame → the turn has the pending text and reads stopped without waiting for a frame.
5. "the end of the stream flushes pending text": the stream ends with deltas pending → the final answer has them.
6. "thinking deltas are batched the same way".
7. The existing `AssistantFollow.test.tsx` passes unchanged in its assertions (the Conversation follows the newest text; scrolling up pauses).

## Constraints

- Vocabulary: Assistant, Conversation, turn, Plan (AGENTS.md rule 9).
- The contract with the assistant service (ADR 0018) does not change; nothing changes in `services/`.
- Frames are driven through `requestAnimationFrame`; tests use fake timers or a stubbed frame, never elapsed time.
- A hidden tab must not stall the stream forever: when no frame fires (document hidden), pending deltas are still applied (state how in the report and cover it with a test titled "a hidden page still receives the text").
- Follow the existing structure of the workspace; no new dependency.

## Out of scope

- Markdown rendering (ticket 01) and component memoisation (ticket 03).
- The persistence of the panel state (ticket 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
