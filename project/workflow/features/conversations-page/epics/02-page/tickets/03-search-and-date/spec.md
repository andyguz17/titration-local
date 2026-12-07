# Ticket 03 · The search and the date filter

Feature: `conversations-page` · Epic: `02-page` · Size: M · Depends on: `02-page/02-page-and-route`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/conversations-page/brief.md` (decisions 8, 12, 13; "The contract", `GET /conversations`)
- `AGENTS.md` (rules 1, 2, 8, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/00-shell/brief.md` (walkthrough 8 and 9, Decision log v3)
- `docs/design/mockups/conversation-first/project/Conversations-Date.dc.html` (S7) and `Conversations-No-Result.dc.html` (S8); every visible text comes from them
- The page built by ticket `02-page/02-page-and-route` (the folder of the page under `apps/web/src/pages/`) and `apps/web/src/services/assistant/index.ts` (the list client)
- `apps/web/src/pages/reports/ReportsLanding.tsx` (a list page with a search and a no-match state)
- `packages/ui/src/components/list-search/list-search.tsx`, `packages/ui/src/components/dropdown-menu/dropdown-menu.tsx`, `packages/ui/src/components/empty/empty.tsx`

## Requirement

The search box and the date control of the page Conversations work.

Search. What the person types narrows the list to the conversations whose name or first question contains it, whatever the case. The Assistant service does the search (`q`); the browser never filters the rows it has. The list follows the typing without a key to confirm, and an empty box means no search.

Date. The date control opens a small menu named "Last message" with five choices, one of them checked: "Any time" (the start), "Today", "Last 7 days", "Last 30 days", "Older than 30 days". Choosing one closes the menu, shows the choice on the control and narrows the list by the date of the last message:

| Choice | Conversations shown |
|---|---|
| Any time | all |
| Today | last message at or after midnight of today in the browser's time zone |
| Last 7 days | last message in the last 7 × 24 hours |
| Last 30 days | last message in the last 30 × 24 hours |
| Older than 30 days | last message before the last 30 × 24 hours |

The service does the filtering (`updatedFrom` inclusive, `updatedTo` exclusive). The search and the date apply together, the list stays newest first and still loads in stretches of 50.

The count on "All" is the total of conversations that match the current search and date.

No result. When the search or the date leaves nothing, the place of the table shows the heading "No conversation matches this search or date", one sentence that names what was asked, and the button "Clear search and date". The head and the filters stay, with what the person typed and chose; "All" shows 0. The button empties the search, sets the date to "Any time" and shows the list again. The sentence follows the one drawn ("Nothing with “hba1c” in its name or its first question had a message in the last 7 days."):

| Search | Date | Sentence |
|---|---|---|
| text | Today | Nothing with “text” in its name or its first question had a message today. |
| text | Last 7 days | Nothing with “text” in its name or its first question had a message in the last 7 days. |
| text | Last 30 days | Nothing with “text” in its name or its first question had a message in the last 30 days. |
| text | Older than 30 days | Nothing with “text” in its name or its first question had a message more than 30 days ago. |
| text | Any time | Nothing has “text” in its name or its first question. |
| none | Today | No conversation had a message today. |
| none | Last 7 days | No conversation had a message in the last 7 days. |
| none | Last 30 days | No conversation had a message in the last 30 days. |
| none | Older than 30 days | No conversation had a message more than 30 days ago. |

## Acceptance

1. Typing part of a name, in another case, leaves only the conversations whose name contains it; "All" shows their number.
2. Typing part of a first question leaves the conversation that was asked it, shown by its name with the question under it.
3. Each search is asked to the service: the request for the list carries `q` with the typed text.
4. The date control opens a menu with the accessible name "Last message" and exactly the five choices in the order above, as radio menu items; the chosen one is checked (`aria-checked="true"`) and the others are not. At the start "Any time" is checked.
5. Choosing "Today", "Last 7 days", "Last 30 days" or "Older than 30 days" shows the choice on the control and narrows the list; "All" follows the result. A conversation with a message of today stays under the first three and leaves under "Older than 30 days".
6. The request carries `updatedFrom` at local midnight for "Today", now minus 7 × 24 hours for "Last 7 days", now minus 30 × 24 hours for "Last 30 days", and only `updatedTo` at now minus 30 × 24 hours for "Older than 30 days"; "Any time" sends neither (test file `apps/web/src/pages/conversations/ConversationsFilters.test.tsx`, with a fixed clock).
7. With nothing matching: the heading "No conversation matches this search or date", the sentence of the table above for the current search and date, the button "Clear search and date", and "All" with 0. The nine sentences are covered by the same test file.
8. "Clear search and date" empties the search box, sets the control to "Any time" and the list shows rows again.

## Constraints

- Every visible text exactly as in the artboards; the quotation marks around the searched text are “ and ”.
- The menu is the menu part of `@helios/ui`; no hand-rolled popover. If a part of `packages/ui` has to change, the package is built (`pnpm --filter @helios/ui build`): the web serves `@helios/ui` from `packages/ui/dist`.
- No filtering or counting of rows in the browser; the total is the service's.
- The searched text is never logged (it can hold clinical text).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- "Saved something" and "Nothing saved": they stay disabled.
- Clearing the selection when the search or the date changes (`04-select-and-delete`).
- Search across the product (pending row 212). A custom range of dates.
- Any change in `services/assistant`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; the test file `apps/web/src/pages/conversations/ConversationsFilters.test.tsx` exists.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green; when `packages/ui` changed, also `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build`.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
