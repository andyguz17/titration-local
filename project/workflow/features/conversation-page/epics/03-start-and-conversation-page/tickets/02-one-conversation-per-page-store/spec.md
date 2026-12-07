# Ticket 02 · The Assistant store serves a page: one conversation per address

Feature: `conversation-page` · Epic: `03-start-and-conversation-page` · Size: M · Depends on: `03-start-and-conversation-page/01-routes-and-new-conversation`

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` ("Behaviour", "States", "Contracts and data")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` ("Settled by logic": Routes, Context, Leaving a conversation that is working, A conversation being opened) and `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/03-start-and-conversation-page/epic.md` ("Notes for the tickets", `02-one-conversation-per-page-store`)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 18, 20)
- `.agents/skills/ui/SKILL.md` ("Composition", "Checks")
- `docs/design/modules/01-conversation/brief.md` ("Patterns fixed here"); artboards `docs/design/mockups/conversation-first/project/Main-Empty.dc.html` and `Quick-Fact.dc.html` (one conversation fills the page; there are no tabs)
- `docs/decisions/0013-web-app-architecture.md`, `docs/decisions/0018-assistant-contract.md` (create a conversation, read one, send, resume, continue and stop a turn), `docs/decisions/0020-assistant-skills-agents-and-client-tools.md` (client tools and their resume)
- `apps/web/README.md` ("Stores", "Client tools", "Rules")
- `apps/web/src/stores/assistant.ts`, `assistant.types.ts`, `assistant.turns.ts`, `assistant.plan.ts`, `assistant.question.ts`, `assistant.persist.ts` and the tests beside them (`assistant.test.ts`, `assistant.pause.test.ts`, `assistant.plan.test.ts`, `assistant.question.test.ts`, `assistant.persist.test.ts`, `assistant.draft.test.ts`); `apps/web/src/services/assistant/index.ts`; `apps/web/src/shell/clientTools.ts`

## Requirement

The Assistant store can serve a page instead of a dock. The address says which conversation is current; nothing stored in the browser does.

- Opening a conversation from its address: given the id of `/conversations/:id`, the store makes that conversation available with its turns, reading it from the Assistant service when it does not hold them. While it is being read the store says so (the existing loading state). An id the service does not know is reported as not found, so the page can show it; a read that fails for another reason is not reported as not found.
- A turn of that conversation that was waiting on a client tool when the page was reloaded is resumed as today (resume after reload).
- Creating a conversation from the first message: a first message sent from Start creates the conversation on the service with the origin `{"path":"/","label":"Conversation"}`, the store tells the caller the id the conversation ended up with as soon as it exists (so the caller can go to `/conversations/<id>` before the answer arrives), and the turn is sent to it.
- A conversation that is working keeps working when the person leaves its page: its stream keeps being read into the store, and opening the conversation again (from Recent, with Back, or by its address without a reload) shows it as it is now.
- Kept exactly as they work today: `ask`, `stop`, `decide`, `answer`, `retry`, `continuePlan`, `loadConversations`, `loadCatalog`, the drive, consume and pump loop, the batching of text, running a client tool and resuming the turn, the typed answer to a question or a confirmation, the connection state and its probe.
- The actions only the dock uses (`openDock`, `closeDock`, `toggleDock`, `setWidth`, the tabs, `showAll`, `showConversationsAbout`, `startAsking`, `askAbout`, `draftHere`, `askHere`) stay as they are, with their callers, until `05-retire-dock-ask-palette-home/01-remove-dock-and-palette` removes them. The page reads none of the dock's state (`openTabs`, `activeId`, `open`, `width`) and none of the stored `titration.assistant.dock.<organization id>` value.

`apps/web/README.md` ("Stores") says what the store offers a page.

## Acceptance

1. Reloading `/conversations/<id>` of an answered conversation shows the same conversation again: the address decides, with no tab or stored state involved.
2. Opening Start after a conversation shows no thread; opening the conversation's address again shows its thread.
3. A first message sent from Start ends on `/conversations/<id>`, where `<id>` is the id the Assistant service gave the conversation, before the answer has ended.
4. Leaving a conversation while the Assistant works and coming back without a reload shows the question and the work or its result; the turn is neither stopped nor failed by leaving.
5. An id the service does not know is reported as not found; a failed read is not (unit test).
6. A turn that waits on a client tool is resumed when its conversation is opened from the address (unit test, as today's resume after reload).
7. `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` exit 0.

## Constraints

- Rule 9: never "chat"; it is the Assistant, a Conversation, a Plan.
- Rule 10: this ticket draws nothing; the states it reports (being opened, not found, not connected) are shown by ticket `04-conversation-page` with the existing lines.
- Rule 2: list in the report the callers and tests of every store member touched. Rule 20: a test that describes behaviour this ticket changes is changed in the same ticket; tests of the dock's actions stay while the actions stay.
- Layer rules of `apps/web/README.md`: the store imports no `react-router` and no React component; pages reach the Assistant only through the store; `src/shell/boundary.test.ts` stays green.
- No change to the Assistant service or to `apps/web/src/services/assistant/assistant.contract.ts`.
- Conversations and turns are never stored in the browser.
- The queue of waiting messages is not built here.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The pages that use the store (tickets `03-start-page` and `04-conversation-page`); Recent and the title (ticket `05-recent-and-title`).
- Suggestions in a turn (`04-the-whole-answer/01-suggestions-under-the-answer`) and the queue with "Send now" (`04-the-whole-answer/03-queue-and-send-now`).
- Removing the dock's actions, its state and the `titration.assistant.dock.*` storage key (`05-retire-dock-ask-palette-home/01-remove-dock-and-palette`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets (nothing new is logged by this ticket).
- Nothing committed; the report lists the files touched.
