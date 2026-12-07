# Ticket 01 · The routes of Start and of a conversation, and New conversation

Feature: `conversation-page` · Epic: `03-start-and-conversation-page` · Size: M · Depends on: `02-assistant-in-a-conversation/01-conversation-page-kind`

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` ("Scope", "Contracts and data")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` ("Settled by logic": Routes, Context, Keyboard shortcuts) and `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/03-start-and-conversation-page/epic.md` ("Notes for the tickets")
- `AGENTS.md` (rules 1, 2, 3, 4, 9, 10, 13, 18, 20)
- `.agents/skills/ui/SKILL.md` ("Composition", "Checks")
- `docs/design/modules/01-conversation/brief.md` ("Walkthrough and why" points 1 and 2); artboards `docs/design/mockups/conversation-first/project/Main-Empty.dc.html` and `Quick-Fact.dc.html` (the menu: New conversation with its `Ctrl N` hint, the brand)
- `docs/decisions/0013-web-app-architecture.md` (the entries table as single source, the note "Amended 2026-11-20"), `docs/decisions/0018-assistant-contract.md` (page kinds, with the amendment written by `02-assistant-in-a-conversation/01-conversation-page-kind`)
- `apps/web/README.md` ("Layers", "Rules")
- `apps/web/src/shell/entries.ts`, `router.tsx`, `pageKind.ts`, `currentPage.ts`, `shortcuts.ts`, `shortcut-list.ts`, `AppSidebar.tsx`, `AppLink.tsx`, `href.ts`, `platform.ts`, `shellClientTools.ts` and their tests (`router.test.ts`, `pageKind.test.ts`, `currentPage.test.tsx`, `shortcuts.test.ts`, `AppSidebar.test.tsx`); `apps/web/src/pages/home/routes.tsx`

## Requirement

The table of entries, still the single source for routes, links and page kinds, gains the two places of the conversation:

- `/` is Start. Its entry replaces `home` as the index route. The Home page no longer renders at any address; its files stay in `apps/web/src/pages/home/`, unrouted, until `05-retire-dock-ask-palette-home/03-remove-home` deletes them.
- `/conversations/:id` is a conversation.
- Both routes open inside the frame and render a page from the new folder `apps/web/src/pages/conversation/` (with its `routes.tsx`, as every page folder). In this ticket each page is only what the route needs to resolve: Start is built by ticket `03-start-page` and the conversation page by ticket `04-conversation-page`.
- Both addresses are the page kind `conversation` for the Assistant, and the page is named "Conversation" to it (the label the service's scenarios use: origin `{"path":"/","label":"Conversation"}`, page `{"path":"/conversations/<id>","label":"Conversation","kind":"conversation"}`).

New conversation in the menu leads somewhere: it is a link to `/` and no longer drawn disabled. Its shortcut works: Mod+N (Ctrl N, or ⌘ N on a Mac, the hint the row already shows) opens `/` from any page. The brand at the top of the menu leads to `/`.

Everything else keeps working unchanged: every other route, the links between pages (`AppLink`, `href`), the other page kinds, the Shell's client tools (`navigate`, `describe_page`), the dock, the palette and the existing shortcuts (they are removed by epic 05, not here).

ADR 0013 is amended in place with a dated note: the two routes, `/` is Start, New conversation has a route. `apps/web/README.md` says the same where it lists the pages.

## Acceptance

1. `/` opens inside the frame and does not show the Home page of the earlier design (no "Needs you", "Pick up" or "Coming up").
2. `/conversations/<any id>` opens inside the frame (the menu and the top bar are there) and is not the unknown-address result.
3. New conversation in the menu is a link, not disabled; pressing it from `/tasks` changes the address to `/`.
4. Pressing Ctrl N on `/tasks` changes the address to `/`.
5. Pressing the brand at the top of the menu from `/tasks` changes the address to `/`.
6. On `/` and on `/conversations/<id>` the page kind is `conversation` (unit test of `pageKindOf` and of the current page; from outside, the catalog is requested with `page=conversation`).
7. `/tasks`, `/data/sources`, `/analyses` and `/admin` open what they open today.
8. `docs/decisions/0013-web-app-architecture.md` names `/conversations/:id` in a dated amendment.
9. `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` exit 0.

## Constraints

- Rule 9: never "chat"; it is the Assistant, a Conversation, a Plan. The label is exactly "New conversation".
- Rule 10: no new screen is designed here; the two pages get their content from tickets 03 and 04.
- Rule 2: list in the report every caller and test of the `home` entry that was checked (`AppLink entry="home"`, `kindOfEntry`, `GO_TO`, the palette, the router's index route). Rule 20: tests that assert Home at `/`, or New conversation disabled, change or go in this ticket; no compatibility path stays.
- Layer rules of `apps/web/README.md`: only `shell/` imports `react-router`; pages read stores and never call the HTTP client; `src/shell/boundary.test.ts` stays green.
- The shortcut is added in `shell/shortcuts.ts` and listed in `shell/shortcut-list.ts`, never as a second listener (ADR 0013, "Consequences").
- The dock, the palette and the Home files are not removed here. Until epic 05 the dock stays mounted.
- No service change. The page kind `conversation` already exists in the contract (`02-assistant-in-a-conversation/01-conversation-page-kind`).
- Another session may be editing `apps/web/src/shell` (rule 18): do not revert changes you did not make.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The store that makes the address's conversation the current one (ticket `02-one-conversation-per-page-store`).
- What Start shows (ticket `03-start-page`) and what a conversation shows (ticket `04-conversation-page`).
- Recent rows as links and the title in the top bar (ticket `05-recent-and-title`).
- Removing the dock, the palette, the other shortcuts or the Home files (`05-retire-dock-ask-palette-home`).
- Routes for Search, Library, Playbooks or the list of conversations (`conversations-page`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets (nothing new is logged by this ticket).
- Nothing committed; the report lists the files touched.
