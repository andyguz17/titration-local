# Ticket 03 · Start

Feature: `conversation-page` · Epic: `03-start-and-conversation-page` · Size: M · Depends on: `01-ui-parts/01-orb`, `01-ui-parts/02-start-composer-and-starters`, `02-assistant-in-a-conversation/02-start-starters`, `03-start-and-conversation-page/02-one-conversation-per-page-store`

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` ("Behaviour": Start, Asking; "States"; scenario S1)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` ("Scope", "Decisions from the briefing" 3 and 4, "Settled by logic": Routes, The orb; "Starter sentences") and `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/03-start-and-conversation-page/epic.md` (scenarios S1 and S4; "Notes for the tickets", `03-start-page`)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 18, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Component library", "Composition", "Checks")
- `docs/design/modules/01-conversation/brief.md` ("Walkthrough and why" points 1 and 2, "Patterns fixed here": the composer); artboard `docs/design/mockups/conversation-first/project/Main-Empty.dc.html`
- `docs/decisions/0013-web-app-architecture.md`, `docs/decisions/0018-assistant-contract.md` (`GET /catalog`, with the amendment for `starters` written by `02-assistant-in-a-conversation/02-start-starters`)
- `apps/web/README.md` ("Layers", "Stores", "Sources and snapshot time", "Rules"); `packages/ui/README.md` ("Assistant parts": the orb, the Start composer and the starter tiles of `01-ui-parts/01-orb` and `01-ui-parts/02-start-composer-and-starters`)
- `apps/web/src/pages/home/greeting.ts`, `greeting.test.ts`, `data-line.ts`, `HomeDataLine.tsx`; `apps/web/src/stores/home.ts` (the `sources` read), `apps/web/src/services/home/index.ts` (`describeSources`), `apps/web/src/stores/organization-clock.ts`, `apps/web/src/stores/useSnapshotReread.ts`, `apps/web/src/stores/session.ts` (`firstName`)
- `apps/web/src/stores/assistant.ts` (`loadCatalog`, `catalogKey`, and what ticket 02 added for a first message), `apps/web/src/shell/AssistantSlashMenu.tsx`, `slashCommands.ts`, `AssistantComposer.tsx` (how the slash menu is wired to a composer), `apps/web/src/shell/useTasksNavigation.ts` (how a page navigates through `shell/`), `apps/web/src/app.config.ts` (`assistantEnabled`)

## Requirement

`/` shows Start, as `Main-Empty` draws it, in the new folder `apps/web/src/pages/conversation/`, composed from the `@helios/ui` parts of epic 01:

- The orb, breathing (still under reduced motion: the part does it).
- The greeting by the local hour and the person's first name: "Good morning, <first name>", "Good afternoon, <first name>" or "Good evening, <first name>", through the existing `greeting(hour, firstName)`, which moves from `apps/web/src/pages/home/` to the conversation pages with its test. Under it: "What are we working on today?".
- The composer, named "Message to the Assistant", with the placeholder "Ask about your lab, or say what you want to make"; Attach, drawn disabled; the playbooks button reading "No playbooks", drawn disabled; the quiet note with the data date; Send.
- The data date: the note reads what the existing `formatDataAsOf` gives ("Data as of …") from the `sources` read of `GET /home/sources`. `formatDataAsOf` and that read move out of the Home page and the Home store into a place that survives Home's removal (a store of its own; the Home page keeps working from it until epic 05 deletes it). While the date is not known, and when it cannot be read, the note is empty: no skeleton, no error text, no Retry.
- Under "Ways to start", the starters the Assistant's catalog serves for the conversation (`GET /catalog?page=conversation`, its `starters` with `command`, `title`, `subtitle`, `text`), as tiles showing the title, with the subtitle as accessible description, in the order served. With the stack's seed they are: "Analyse something · Get the numbers behind a question", "Write a report · Turn results into a document to share", "Follow up on a finding · Give someone a task and track it", "See our data · What we receive and how fresh it is". With the Assistant unreachable, the Assistant turned off in configuration, the catalog still loading or no starters served, the tiles and their label are not shown and the composer still works.
- The playbooks section in its empty form: "No playbooks yet", the link "Browse playbooks" drawn disabled, and the text "Install one, or make your own, and the questions it answers show up here. Until then the Assistant answers from your data."

Asking from Start:

- Sending a message from the composer creates the conversation (origin `/`), takes the person to `/conversations/<id>` and sends the message there as the first question. The context of the turn is the conversation page (`kind` `conversation`).
- Pressing a starter does the same with the starter's sentence (`text`) as the question and its `command`: "Analyse something" sends "I want to analyse something", "Write a report" sends "I want to write a report", "Follow up on a finding" sends "I want to follow up on a finding", "See our data" sends "What data do we receive and how fresh is it?".
- Typing `/` in the composer lists the commands of the conversation with the existing slash menu; choosing one inserts it, and sending a message that starts with a command sends that command, as in the dock today.
- An empty message is not sent. When the conversation cannot be created because the Assistant is not reachable, the person still lands on the conversation, which shows the question kept and the not-connected line (the states are ticket `04-conversation-page`'s).

Start has no title in the top bar and shows no thread.

## Acceptance

1. `/` shows, top to bottom: the orb; a heading "Good morning, <first name>", "Good afternoon, <first name>" or "Good evening, <first name>" by the browser's local hour; "What are we working on today?"; the composer with the placeholder "Ask about your lab, or say what you want to make".
2. In the composer, Attach and the button "No playbooks" are disabled; Send is disabled while the composer is empty.
3. The quiet note of the composer starts with "Data as of " when the data date is known and is empty otherwise; it never shows an error or a Retry.
4. A group named "Ways to start" has exactly four tiles, in this order, each showing its title and carrying its subtitle as accessible description: "Analyse something" / "Get the numbers behind a question", "Write a report" / "Turn results into a document to share", "Follow up on a finding" / "Give someone a task and track it", "See our data" / "What we receive and how fresh it is".
5. The page shows "No playbooks yet", a disabled "Browse playbooks", and the text "Install one, or make your own, and the questions it answers show up here. Until then the Assistant answers from your data."
6. Typing a message and sending it changes the address to `/conversations/<id>` and the message is the first question of that conversation, which the Assistant answers.
7. Pressing "See our data" changes the address to `/conversations/<id>` and the first question reads "What data do we receive and how fresh is it?".
8. Typing `/` in the composer of Start opens the list of commands; it lists `/attention` and `/fresh`.
9. With the catalog unavailable or empty, no tile and no "Ways to start" label is shown and a typed message is still sent (unit test).
10. `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` exit 0.

## Constraints

- Rule 9: never "chat"; it is the Assistant, a Conversation, a Plan. Copy exactly as quoted above.
- Rule 10: nothing is added that `Main-Empty` does not draw, except the slash menu, kept with its existing component (pending row 240). The playbook questions of `Main.dc.html` are not built.
- A drawn control without its functionality is shown disabled, never wired to a stand-in: Attach, the playbooks button and "Browse playbooks".
- Compose `@helios/ui` parts only; no hand-rolled markup for the orb, the composer or the tiles, and colours only from the theme.
- Layer rules of `apps/web/README.md`: the page reads stores and never calls the HTTP client; only `shell/` imports `react-router`, so going to the conversation uses a hook in `shell/`; `src/shell/boundary.test.ts` stays green.
- Rule 2: list in the report the callers of `greeting`, `formatDataAsOf` and the Home store's `sources` that were checked; Home's own files keep compiling and its tests keep passing until epic 05. Rule 20: tests move with what moves; no copy of the helpers is left behind in `pages/home/`.
- The data date is never invented: no date from the browser's clock, no fixed date.
- No change to the Assistant service or the Titration service.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The conversation page and its states (ticket `04-conversation-page`); Recent and the title (ticket `05-recent-and-title`).
- Enabling Attach (`conversation-documents`), the playbooks button and the questions of installed playbooks (`conversation-playbook-questions`), and a destination for "Browse playbooks".
- Deleting the Home page, its store and `GET /home/recent`, `GET /home/upcoming` (`05-retire-dock-ask-palette-home/03-remove-home`).
- What the Assistant answers to a starter: its instructions are `02-assistant-in-a-conversation/02-start-starters`'s.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets (nothing new is logged by this ticket).
- Nothing committed; the report lists the files touched.
