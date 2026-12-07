# Epic 03 · Start and the conversation page

Feature: `conversation-page` · Status: see `state.json`

## Goal

Titration opens on Start. The person is greeted, sees the composer and four starters, asks, and lands on a conversation page where the Assistant works in view and the answer has its shape. The Plan, questions from the Assistant, confirmations and the slash menu work there as they did in the dock. New conversation and the Recent rows of the menu lead somewhere.

## Why this is one testable unit

Someone opens the web address, asks a question and reads the answer. Everything is on two pages and the menu.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py conversation-page up
```

Open: http://localhost:5474. Ready when: the greeting and the composer show.

## Scenarios

### S1 · Start

- Given: the stack up, no playbooks
- When: the person opens http://localhost:5474/
- Then: they see the orb, "Good morning, <first name>" (or afternoon or evening by the local hour) with "What are we working on today?" under it, the composer with the placeholder "Ask about your lab, or say what you want to make", Attach and "No playbooks" disabled, the note "Data as of <date and time>", four starters under "Ways to start", and "No playbooks yet" with the link "Browse playbooks" (disabled) and the text "Install one, or make your own, and the questions it answers show up here. Until then the Assistant answers from your data."

### S2 · An answer

- Given: Start
- When: the person types "How many patients do we have?" and sends it
- Then: the address becomes `/conversations/<id>`; the question shows in the thread; while the Assistant works they see what is done so far, one live line and Stop in the composer; when it ends they see "Worked for N s", the answer, and the line "From your data · as of <date> · How this was counted"; the top bar shows the conversation's title; the composer's placeholder is "Ask a follow-up"

### S3 · What it did

- Given: an answered question
- When: the person presses "Worked for N s", then "How this was counted"
- Then: the trace of steps opens under the line both times

### S4 · A starter

- Given: Start
- When: the person presses "See our data"
- Then: the conversation opens with the question "What data do we receive and how fresh is it?" and the Assistant answers

### S5 · Stop

- Given: the Assistant working
- When: the person presses Stop
- Then: the work stops, the answer shows the stopped status ("Stopped"), and the composer accepts a new message

### S6 · A Plan, a question and the slash menu

- Given: a conversation
- When: the person asks "Create an analysis of patients by gender", and later types `/` in the composer
- Then: the Plan shows as a card with its steps and Approve plan, nothing is created until it is approved, and after approval its steps show their progress; typing `/` lists the commands, among them `/attention` and `/fresh` with their descriptions

### S7 · New conversation and Recent

- Given: an answered conversation
- When: the person presses New conversation in the menu (or Ctrl N), then presses the first row of Recent
- Then: New conversation shows Start; the Recent row opens the conversation with its thread and is marked as the current one; reloading the page keeps it

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-routes-and-new-conversation` | M | `02-assistant-in-a-conversation/01-conversation-page-kind` | `/` and `/conversations/:id` in the route table; New conversation enabled with Ctrl N; the brand leads to `/`; page kind `conversation`; ADR 0013 amendment |
| `02-one-conversation-per-page-store` | M | `01-routes-and-new-conversation` | The Assistant store serves a page: the conversation of the address is the current one, opened or created from the route; no tabs, no dock state |
| `03-start-page` | M | `01-ui-parts/01-orb`, `01-ui-parts/02-start-composer-and-starters`, `02-assistant-in-a-conversation/02-start-starters`, `02-one-conversation-per-page-store` | Start: orb, greeting, composer with the data date, starters from the catalog, "No playbooks yet"; the first message creates the conversation and goes to its page |
| `04-conversation-page` | L | `01-ui-parts/05-thread-status-line`, `02-one-conversation-per-page-store` | The thread in a centred column with the composer at the foot: question, work in view with Stop, "Worked for N s" with the trace, answer, sources line, Plan, question, confirmation, slash menu, every state |
| `05-recent-and-title` | S | `04-conversation-page` | A Recent row opens its conversation and is marked while open; the top bar shows the conversation's title |

## Notes for the tickets

- Layer rules of `apps/web/README.md` hold (`src/shell/boundary.test.ts`): pages read stores, only `shell/` imports `react-router`. The new pages live in `apps/web/src/pages/conversation/`.
- In this epic the dock, the palette and Home still exist in the code (epic 05 removes them) but `/` no longer renders Home. Until epic 05, the dock stays mounted; validation steps are written for the finished feature, where it is gone.
- `01-routes-and-new-conversation`: `entries.ts` gains the Start entry at `/` (replacing `home` as the index route; the Home page files stay until epic 05, unrouted) and the conversation route; `menu`'s `new-conversation` gets `leads` to `/` and the Mod+N shortcut in `shortcuts.ts`; `pageKind.ts` maps both to `conversation`. ADR 0013 gets a dated amendment: the two routes, `/` is Start, New conversation has a route.
- `02-one-conversation-per-page-store`: `apps/web/src/stores/assistant.ts` today persists `openTabs`, `activeId`, `open`, `width` under `titration.assistant.dock.<organization id>`. The page store needs none of it: the address says which conversation is current. Keep `ask`, `stop`, `decide`, `answer`, `retry`, `continuePlan`, `loadConversations`, `loadCatalog`, the drive/consume/pump loop, client-tool resume and resume after reload. Actions that only the dock uses (`openDock`, tabs, `showAll`, `startAsking`, `askAbout`, `draftHere`, `askHere`) stay until epic 05 removes their callers. A conversation that is working keeps working when the person leaves its page.
- `03-start-page`: the greeting reuses `greeting(hour, firstName)` (move `apps/web/src/pages/home/greeting.ts` to the conversation pages); the data date reuses `formatDataAsOf` and the `sources` read of `GET /home/sources` (move them out of the Home store into a store that survives Home's removal). When the data date cannot be read the note is empty. Starters come from `GET /catalog?page=conversation`; with the Assistant unreachable or the catalog empty the four tiles are not shown and the composer still works. Sending from Start creates the conversation (`createConversation` with origin `/`), navigates to `/conversations/<id>` and sends the turn. Attach, the playbooks button and "Browse playbooks" are drawn disabled.
- `04-conversation-page`: move the thread out of the dock by reusing the existing views (`AssistantTrace`, `AssistantConfirmation`, `AssistantPlanSteps`, `AssistantQuestionView`, `AssistantTurnStatus`, `AssistantAnswerView`, `AssistantTurnDocuments`, `AssistantSlashMenu`, `AssistantNotConnected`, `useFollowEnd`) in a page column built with `SplitConversation`, `SplitConversationBody`, `SplitConversationFoot` of `@helios/ui`. "Worked for N s" uses `formatWorked` over the turn's start and end; "How this was counted" opens the same trace. The composer has no "On <page>" chip; its placeholder is "Ask a follow-up", and "Add something while it works" while the Assistant works. States: a conversation being opened shows the existing loading line; an address with an unknown id shows the page's not-found state; the Assistant unreachable shows "The Assistant is not connected yet. Your question is kept in this conversation."; stopped and failed show the existing status (Retry on failed and not sent, as today). An unknown id reads "This conversation does not exist." (pending row 246).
- `05-recent-and-title`: `RecentConversations.tsx` rows become links to `/conversations/<id>` and carry the current mark (`aria-current="page"`); "See all" stays disabled. `AppTopbar`'s `title` shows the conversation's title; on Start there is no title.
- Validation: the stack of slot 3 through the browser. Steps that depend on the model check structure (a "Worked for" line exists, an answer exists, the address changed), never exact sentences. Steps for the Plan may ask for an analysis and check that a card with "Approve plan" appears; if the Assistant asks a question first, answering it is part of the step.
