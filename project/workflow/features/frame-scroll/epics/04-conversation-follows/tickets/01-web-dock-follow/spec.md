# Ticket 01 · The Conversation follows the newest text

Feature: `frame-scroll` · Epic: `04-conversation-follows` · Size: M · Depends on: `02-frame-scroll/02-web-frame-height`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 15)
- `.agents/skills/ui/SKILL.md`
- `apps/web/README.md`, section "Assistant dock"
- `docs/design/modules/00-shell/brief.md`, point 4 and Decision log row `2026-11-05 | v16` (epic 01)
- `apps/web/src/shell/AssistantDock.tsx` (`AssistantPanel` `sticky top-0 h-svh`, `AssistantHeader`, `AssistantBody`, `AssistantComposer`)
- `apps/web/src/shell/AssistantConversation.tsx` (the `end` ref and `useEffect(() => end.current?.scrollIntoView({ block: "end" }), [turnCount])`)
- `packages/ui/src/components/assistant-panel/assistant-panel.tsx` (`AssistantBody` = `data-slot="assistant-body"`, `overflow-auto`, spreads props so a `ref` reaches the element)
- `apps/web/src/stores/assistant.ts` (`for await (const event of events)`), `assistant.turns.ts` (`applyTurnEvent`: `thinking`, `text` deltas, trace, status), `apps/web/src/stores/assistant.test.ts`
- `apps/web/src/shell/AssistantDock.test.tsx`, `apps/web/vitest.setup.ts` (`scrollIntoView` is a no-op in jsdom)

## Requirement

The Conversation follows the newest text inside the dock's own scroll region and never scrolls the page.

- **The scroll target is `AssistantBody`** (`[data-slot="assistant-body"]`), not the window: the follow sets the body's `scrollTop` (or scrolls the end marker with `scrollIntoView` restricted to the nearest scroll container only if it can be proven never to move the window; setting `scrollTop` is the safe choice). `window.scrollY` stays 0 whatever the dock does.
- **Follow while at the bottom.** The Conversation is "at the bottom" when the body's `scrollTop + clientHeight` is within one line (24 px) of `scrollHeight`. While at the bottom, every change of the open Conversation (new turn, text delta, thinking line, trace step, status line, Plan card, confirmation card, answer end) keeps the end in view. The follow runs after the DOM updated (layout effect or `requestAnimationFrame`), on every store change of that Conversation, not only when the turn count changes.
- **Pause when scrolled up.** When the person scrolls the body so that it is no longer at the bottom, the follow stops; new text arrives below without moving the view. Resume when the person scrolls back within the threshold.
- **Send goes to the end.** When the person sends a message (a new turn of their own appears), the body scrolls to the end even if it was scrolled up, and the follow is on again.
- **Open at the end.** Opening a Conversation (switching tabs, opening from `All conversations`, the dock opening with a Conversation) shows its end.
- **No control.** No "Go to the end" button, no badge.
- **Streaming unchanged.** The stores and services are untouched; this is a presentation concern of `AssistantConversation` (and, if a hook is extracted, `apps/web/src/shell/`).

Tests (jsdom; define `scrollHeight`, `clientHeight` and `scrollTop` on the body element with `Object.defineProperty` in the test): at the bottom, a text delta moves `scrollTop` to the end; scrolled up by 200 px, a text delta leaves `scrollTop` unchanged; back within 24 px of the end, the next delta follows; a new question from the person scrolls to the end from anywhere; the window is never scrolled (`window.scrollTo` / `scrollIntoView` not called on the window).

A dated line in `apps/web/README.md`, section "Assistant dock": the Conversation follows the newest text while at the bottom; scrolling up pauses; sending goes to the end.

## Acceptance

1. Given an open Conversation at the bottom and a streaming answer, when text arrives, then the dock body's `scrollTop + clientHeight` stays within 24 px of `scrollHeight` throughout, and `window.scrollY` stays 0.
2. Given the body scrolled up by at least 300 px while an answer streams, when more text arrives, then `scrollTop` does not change.
3. Given that paused state, when the body is scrolled back to the end, then the next text keeps the end in view.
4. Given the body scrolled to the top, when the person sends a question, then the body scrolls to the end.
5. Given two Conversations, when the person switches to the other tab, then its body is at the end.
6. `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green, with tests for 1 to 4.

## Constraints

- Vocabulary: *Assistant*, *Conversation*, *dock*; never "chat".
- No change to `packages/ui` unless `AssistantBody` needs to expose something; if so, add it there and say so in the report.
- No new dependency.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A "Go to the end" control (declined, undrawn).
- The dock's width, tabs or composer.
- The trace line and the Plan card contents.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
