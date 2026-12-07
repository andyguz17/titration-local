# Ticket 02 · The page Conversations and its route

Feature: `conversations-page` · Epic: `02-page` · Size: M · Depends on: `02-page/01-web-client`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/conversations-page/brief.md` (Scope, decisions 1, 2, 3, 12; "Areas touched")
- `AGENTS.md` (rules 1, 2, 8, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/00-shell/brief.md` (walkthrough 5, "Patterns fixed here", Decision log v3)
- `docs/design/mockups/conversation-first/project/Conversations.dc.html` (S1; every visible text comes from it) and `conversation-first.css` in the same folder (section of 2026-11-23)
- `docs/decisions/0013-web-app-architecture.md`, `docs/decisions/0012-helios-ui-component-library.md`
- `apps/web/src/shell/entries.ts`, `apps/web/src/shell/pageKind.ts`, `apps/web/src/shell/router.tsx`, `apps/web/src/shell/RecentConversations.tsx`, `apps/web/src/shell/AppLink.tsx`
- `apps/web/src/pages/reports/ReportsLanding.tsx`, `apps/web/src/pages/analyses/AnalysesLanding.tsx`, `apps/web/src/pages/analyses/AnalysesTable.tsx` (the list pages to follow)
- `apps/web/src/services/assistant/index.ts` (the list client of ticket `02-page/01-web-client`)
- `packages/ui/src/components/table/table.tsx` (`TableVirtualBody`), `packages/ui/src/components/page-head/page-head.tsx`, `packages/ui/src/components/tabs/segmented.tsx`, `packages/ui/src/components/list-search/list-search.tsx`, `packages/ui/src/components/dropdown-menu/dropdown-menu.tsx`, `packages/ui/src/components/sidebar/sidebar.tsx` (`SidebarGroupAction`)

## Requirement

The application gains the page Conversations at `/conversations`, and See all beside Recent becomes a link to it. The rows of Recent stay disabled. On the page no item of the menu is marked current.

The page, as artboard S1 draws it:

- Head: the title "Conversations", under it "Every conversation you have had with the Assistant.", and at the right the button "New conversation", disabled.
- Filters line: the group "Show" with "All" pressed and its count, then "Saved something" and "Nothing saved", both disabled and without a count; the search box named "Search conversations" with the placeholder "Search by name or by what was asked"; the date control reading "Any time". The search and the date control are in place here; what they do is ticket `02-page/03-search-and-date`.
- The table with the columns "Conversation", "What it saved" and "Last message". Each row shows the conversation's name as plain text with its first question under it (nothing under the name when the conversation has no first question), an empty cell under "What it saved", and the date of the last message.
- The date of the last message, in the time zone of the browser: a message of today reads "Today" and the hour and minute in 24 hours ("Today 09:41"); one of the calendar day before reads "Yesterday"; anything older reads the date as year, month and day ("2026-10-05").
- The count on "All" is the total the service answers for the list.

The list is ordered newest last message first. It shows every conversation of the Organization: the first 50 are read when the page opens and the next 50 each time the person scrolls near the end of what is loaded, until the service says there is no more. There is no cap and no text such as "first 50".

Checking rows, the line at the foot and renaming a name are other tickets (`04-select-and-delete`, `03-rename`); this ticket leaves room for them and builds none of them.

## Acceptance

1. In the menu, "See all" is a link to `/conversations`, not disabled; pressing it opens the page. The rows of Recent are still disabled.
2. On `/conversations` no menu item is current.
3. The head shows the title "Conversations", the sentence "Every conversation you have had with the Assistant." and the button "New conversation", disabled.
4. "All" is pressed and carries the total of the list; "Saved something" and "Nothing saved" are disabled and carry no number.
5. The search box has the accessible name "Search conversations" and the placeholder "Search by name or by what was asked"; the date control reads "Any time".
6. The table has the column heads "Conversation", "What it saved", "Last message", in that order.
7. A row shows the name, not as a link, with the first question under it; pressing the name changes neither the address nor the page. The cell under "What it saved" is empty.
8. Dates read "Today" plus hour and minute, "Yesterday", or the year-month-day date, by the browser's time zone (test file `apps/web/src/pages/conversations/lastMessage.test.ts` covers the three, the minute before and after local midnight included).
9. Rows are ordered newest last message first.
10. With more than 50 conversations, the page first asks for one stretch (no cursor, 50 conversations), and asks for the next with the cursor of the previous answer when the person scrolls to the end; every conversation can be reached by scrolling. No text of the page reads "first" followed by a number.

## Constraints

- Parts from `@helios/ui`; no hand-rolled markup for the head, the segmented group, the search, the menu control or the table. If a part of `packages/ui` has to change, the package is built (`pnpm --filter @helios/ui build`): the web serves `@helios/ui` from `packages/ui/dist`.
- Every visible text exactly as in the artboard; vocabulary Assistant, Conversation, Organization; never "chat".
- Nothing drawn without its function is live: "New conversation", "Saved something", "Nothing saved" are disabled; the name opens nothing and nothing is wired to the old Assistant dock.
- No stand-in data under "What it saved".
- `services/assistant` is not changed. If the table of entries needs a page kind for this page, use an existing kind and name it in the report.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- What the search and the date control do, and the no-result state (`02-page/03-search-and-date`).
- Empty, loading, error and not-available states beyond not breaking (`02-page/04-states`).
- The checkbox column, the selection line, delete (`04-select-and-delete`); rename (`03-rename`).
- Opening a conversation, the Recent rows, New conversation in the menu (`conversation-page`, module 01).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; the test file `apps/web/src/pages/conversations/lastMessage.test.ts` exists.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green; when `packages/ui` changed, also `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build`.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
