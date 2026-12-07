# Ticket 05 · Recent opens a conversation, and the top bar names it

Feature: `conversation-page` · Epic: `03-start-and-conversation-page` · Size: S · Depends on: `03-start-and-conversation-page/04-conversation-page`

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` ("Scope", "Behaviour")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` ("Scope": New conversation and Recent; "Settled by logic": Routes, Leaving a conversation that is working) and `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/03-start-and-conversation-page/epic.md` (scenario S7; "Notes for the tickets", `05-recent-and-title`)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 18, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Composition", "Checks")
- `docs/design/modules/01-conversation/brief.md` ("Walkthrough and why" point 3); artboards `docs/design/mockups/conversation-first/project/Quick-Fact.dc.html` and `Cannot-Answer.dc.html` (the title in the top bar; the Recent row of the open conversation marked), `Main-Empty.dc.html` (Start: no title, no row marked)
- `docs/decisions/0013-web-app-architecture.md`, `docs/decisions/0018-assistant-contract.md` (`GET /conversations`: Organization scoped, newest change first, the title rule)
- `apps/web/README.md` ("Layers", "Rules")
- `apps/web/src/shell/RecentConversations.tsx`, `RecentConversations.test.tsx`, `AppTopbar.tsx`, `AppTopbar.test.tsx`, `Shell.tsx`, `AppSidebar.tsx`, `entries.ts`, `href.ts`, `AppLink.tsx`; `apps/web/src/stores/assistant.ts` (`conversations`, `loadConversations`, `titleFromQuestion`); `packages/ui/src/components/topbar/topbar.tsx` (`TopbarTitle`)

## Requirement

Recent in the menu opens things. Each of its rows (the five conversations of the Organization that changed last, newest first, each by its title on one line, as today) is a link to `/conversations/<id>` and is no longer drawn disabled. The row of the conversation that is open is marked as the current one (`aria-current="page"`), as `Quick-Fact` draws it; on Start and on every other page no row is marked. "See all" stays disabled (`conversations-page` enables it).

Opening a row shows that conversation with its thread, without a reload of the application. A conversation that was working when the person left it shows as it is now.

The top bar shows the title of the conversation that is open, in its title area (`AppTopbar`'s `title`), as `Quick-Fact` draws it. The title is the conversation's title as Recent shows it; it appears as soon as the conversation has one (a conversation started from Start is named by its first question) and follows a change of the title without a reload. On Start, and on every page that is not a conversation, the top bar shows no title. A conversation that does not exist shows no title.

The rest of Recent keeps working as today: the list is read when the frame loads and when the Organization changes, it follows the list the application holds (a conversation started from Start shows up as the first row without a reload), and with nothing to list it shows the label and "See all" with no rows and no other text.

## Acceptance

1. Each row of Recent is a link whose address is `/conversations/<id>`; none is disabled; "See all" is disabled.
2. After a first question is sent from Start, the first row of Recent shows that conversation's title, without a reload, and is marked current (`aria-current="page"`); no other row is marked.
3. On that conversation the top bar's title area shows the same title as its Recent row.
4. On Start and on `/tasks` no row of Recent is marked current and the top bar shows no title.
5. Pressing a row from another page changes the address to `/conversations/<id>` and shows that conversation's thread; the row is marked current and the top bar shows its title.
6. Reloading the page on a conversation keeps the address, the thread, the mark on its row and the title.
7. `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` exit 0.

## Constraints

- Rule 9: never "chat"; it is the Assistant, a Conversation, a Plan. Vocabulary: "Recent", "See all".
- Rule 10: nothing is added that the artboards do not draw: no icon, no time and no menu on a row, and no control beside the title.
- Compose `@helios/ui` parts only (the Recent parts of the sidebar, `TopbarTitle`); no hand-rolled markup.
- Layer rules of `apps/web/README.md`: only `shell/` imports `react-router`; `src/shell/boundary.test.ts` stays green. The top bar holds no action of the page.
- Reuse the existing reading of conversations; no second request path and no change to the Assistant service. Requests carry the Organization as today; nothing is filtered by person (pending row 234).
- Rule 20: the tests that assert disabled rows, no current row, or an always-empty title change or go in this ticket; no compatibility path stays.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The page "See all" opens, renaming or deleting a conversation (`conversations-page`).
- Drawn empty, loading or error states of Recent (pending row 214).
- A title for any page that is not a conversation.
- Removing the dock's list of conversations (`05-retire-dock-ask-palette-home/01-remove-dock-and-palette`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets (nothing new is logged by this ticket).
- Nothing committed; the report lists the files touched.
