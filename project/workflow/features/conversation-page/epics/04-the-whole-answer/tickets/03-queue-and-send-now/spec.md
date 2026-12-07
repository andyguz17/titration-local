# Ticket 03 · The queue and "Send now"

Feature: `conversation-page` · Epic: `04-the-whole-answer` · Size: M · Depends on: `01-ui-parts/06-queued-message`, `03-start-and-conversation-page/04-conversation-page`

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` ("Scope": while the Assistant works another message can be written; "Behaviour": Asking)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` ("Decisions from the briefing" 5; "Settled by logic": The queue, Stopped or failed mid-answer, Leaving a conversation that is working) and `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/04-the-whole-answer/epic.md` (scenarios S4, S5, S6, "Notes for the tickets")
- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Composition", "Checks")
- `docs/design/modules/01-conversation/brief.md` ("Patterns fixed here": While it works the composer shows Stop and accepts another message)
- `docs/design/mockups/conversation-first/project/Artifact-Making.dc.html`, its left column only (the thread while the Assistant works, Stop in the composer)
- `docs/design/05-pending.md` row 241 (the waiting message is built, not drawn)
- `apps/web/src/stores/assistant.ts` (`ask` with its typed-answer rule `lastPersonWait`, `stop`, `retry`, the drive, consume and pump loop, client-tool resume), `apps/web/src/stores/assistant.types.ts`, `apps/web/src/stores/assistant.turns.ts`, `apps/web/src/stores/assistant.pause.test.ts`, `apps/web/src/stores/assistant.question.ts`
- `apps/web/src/shell/AssistantComposer.tsx` (today Enter is held while the Assistant works), `apps/web/src/shell/AssistantTurnStatus.tsx`, `apps/web/src/shell/useFollowEnd.ts`
- The conversation page and its composer built by `03-start-and-conversation-page/04-conversation-page` in `apps/web/src/pages/conversation/`, and the waiting message part of `@helios/ui` built by `01-ui-parts/06-queued-message`
- `apps/web/README.md` ("Layers", "Rules", "Stores")

## Requirement

A message sent while the Assistant works is queued. It shows at the end of the thread as the person's message marked "Waiting", with "Send now" and a control to remove it. Several messages wait in the order they were sent. The composer keeps showing Stop while the Assistant works and empties after each message it takes.

When a message is queued. While a turn of the conversation is running, or paused on a tool the page runs for the Assistant, sending from the composer adds to the queue instead of sending. The exception that exists today stays: while the Assistant waits for the person's answer to its question or to a confirmation, typed text is that answer, not a queued message.

When the queue moves by itself. When a turn ends as answered, the first waiting message is sent as the person's next question; the following one is sent when that answer ends as answered, and so on.

When the queue holds. When a turn ends because the person pressed Stop, fails, or pauses on a Plan or a question, nothing is sent by itself: the waiting messages stay, in order, each with "Send now", which then just sends it, and its remove control.

"Send now". On a waiting message while the Assistant works, it stops the work under way (that turn shows the stopped status, as with Stop) and sends that message at once. On a later message of the queue it sends that one and leaves the others waiting in their order.

Remove. A removed message leaves the thread and is never sent.

The queue is state of the web store, per conversation. It is not persisted: a reload drops the waiting messages. Nothing changes on the Assistant service.

## Acceptance

1. With the Assistant working, typing "only for women" and pressing Enter, then "and by age" and Enter, shows both at the end of the thread, in that order, each marked "Waiting" with "Send now" and a control to remove it; the composer is empty and shows Stop; neither has a "Worked for" line or an answer.
2. When the answer under way ends as answered, the first waiting message becomes the next question without any action from the person, and the Assistant works on it; the second keeps waiting and is sent after that answer ends as answered.
3. The questions end in the thread in the order they were sent, each with its own answer.
4. Pressing "Send now" on the only waiting message while the Assistant works: the turn under way shows the stopped status, and the message is a question the Assistant works on at once.
5. With two messages waiting, "Send now" on the second sends the second; the first is still waiting, and is sent by itself when that answer ends as answered (unit test).
6. Removing a waiting message takes it out of the thread; it never shows as a question afterwards, also after the answers that follow.
7. After the person presses Stop with a message waiting, the message stays waiting and is not sent; its "Send now" then sends it. The same holds after a turn fails and while a turn is paused on a Plan or a question (unit tests for the failed and paused cases).
8. While the Assistant waits for an answer to its question or a confirmation, text typed in the composer answers it as today and no waiting message is created (unit test).
9. Reloading the page with a message waiting shows no waiting message, and its text is never sent.
10. A queue in one conversation never shows in, or sends to, another conversation (unit test).
11. An empty or blank message is not queued.

## Constraints

- The queue lives in the `assistant` store (`apps/web/src/stores/`), keyed by conversation; no browser storage, no request, no field of the Assistant's contract. A queued message is sent through the same `ask` as the composer and `Send now` stops through the same `stop`; no second sending or stopping path.
- Compose the waiting message part of `@helios/ui` (`01-ui-parts/06-queued-message`); no hand-rolled markup. Copy is exactly "Waiting" and "Send now" (rule 10); no other new text, no counter, no banner.
- The composer shows Stop, not Send, while the Assistant works; Enter is what sends into the queue. Shift+Enter keeps adding a line.
- The typed-answer rule of `ask` (a question or a confirmation waiting) is not changed.
- Layer rules of `apps/web/README.md` hold (`apps/web/src/shell/boundary.test.ts`): pages read stores and never call the HTTP client, services never import React, only `shell/` imports `react-router`.
- Log nothing new on the service; no message text in any log (rule 12).
- Vocabulary (rule 9): the Assistant, a conversation, a message that waits; never "chat".
- Tests guard the rules (rule 20): the order, what moves the queue and what holds it, "Send now", remove, the typed-answer exception, one queue per conversation. The test that asserts Enter is held while the Assistant works is changed here, not kept.
- `apps/web/README.md` ("Stores" and the conversation section) describes the queue and that it is not persisted (rule 13).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The waiting message part itself (`01-ui-parts/06-queued-message`).
- Keeping the queue across a reload or on the service (decided: it lives in the browser).
- Editing a waiting message, reordering the queue, attaching documents to a waiting message (`conversation-documents`).
- A drawing of the waiting message (pending row 241).
- Suggestions (`04-the-whole-answer/01-suggestions-under-the-answer`; if that ticket landed first, this one adds "not while a message waits" to when its group shows) and links (`04-the-whole-answer/02-links-and-data-date-line`).
- Removing the dock and its composer (`05-retire-dock-ask-palette-home/01-remove-dock-and-palette`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs unchanged; no protected health information, no message text, no secrets.
- Nothing committed; the report lists the files touched.
