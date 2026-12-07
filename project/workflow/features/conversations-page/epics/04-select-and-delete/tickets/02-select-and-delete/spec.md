# Ticket 02 · Select conversations and delete them

Feature: `conversations-page` · Epic: `04-select-and-delete` · Size: M · Depends on: `01-assistant-contract/04-delete`, `02-page/02-page-and-route`, `04-select-and-delete/01-selection-foot`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/conversations-page/brief.md` (decisions 5, 7, 9, 10, 11, 12 and 16; "The contract", `POST /conversations/delete`)
- `AGENTS.md` (rules 1, 2, 8, 9, 10, 11, 12, 13, 19, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/00-shell/brief.md` ("Walkthrough and why" point 6, "Patterns fixed here", "Decision log" v3)
- `docs/design/mockups/conversation-first/project/Conversations-Delete.dc.html` (S2), `Conversations-Delete-One.dc.html` (S5), `Conversations-Delete-Failed.dc.html` (S6) and the section of 2026-11-23 in `conversation-first.css`
- `docs/decisions/0013-web-app-architecture.md`, `docs/decisions/0018-assistant-contract.md` with its amendment from ticket `01-assistant-contract/01-decision-record`
- `apps/web/src/services/assistant/index.ts`, `apps/web/src/services/assistant/assistant.contract.ts`
- `apps/web/src/stores/assistant.ts` (the open tabs of the Assistant dock, the running turns), `apps/web/src/stores/assistant.types.ts`, `apps/web/src/stores/assistant.persist.ts`
- `apps/web/src/shell/RecentConversations.tsx`, `apps/web/src/shell/AssistantDock.tsx`
- The page built by `02-page/02-page-and-route` and the piece built by `04-select-and-delete/01-selection-foot`
- `packages/ui/src/components/form-controls/checkbox.tsx`, `packages/ui/src/components/table/table.tsx`

## Requirement

On the page `/conversations` every row starts with a checkbox whose accessible name is "Select" followed by the name of the conversation. The head of that column has no checkbox (there is no select-all) and a row has no menu.

While one or more rows are checked, the line at the foot of the page shows (the piece of ticket 01, a group named "For the selected conversations"): "1 selected" or "N selected", the sentence "Deleted conversations cannot be brought back. What they saved stays in the Library.", then Cancel and Delete. The line stays in view at the foot of the page while the list scrolls; the head, the search and the date filter do not move and keep working. With nothing checked there is no line.

- Cancel unchecks every row.
- Changing the search or the date unchecks every row, so a row that is not shown is never deleted.
- Delete asks the Assistant to delete the checked conversations in one request (`POST /conversations/delete`). When it answers, the rows leave the list without a reload, the count on All goes down by as many, the line goes away, Recent loses those conversations without a reload, and a deleted conversation that is open in the Assistant dock closes there and leaves the copy the browser stores. A conversation in which the Assistant is working is deleted like any other.
- When the delete fails nothing is removed: the line stays, its sentence reads "The conversations could not be deleted. Nothing was removed." with the first sentence in the danger colour, and the rows stay checked. Cancel and Delete keep working.

The ticket includes the web client's function for the delete and the store's action that uses it.

## Acceptance

1. Every row has a checkbox named "Select <name of the conversation>"; the head of the list has none; no row has a menu button.
2. With nothing checked the group "For the selected conversations" is not on the page.
3. Checking one row shows the group with "1 selected", the sentence "Deleted conversations cannot be brought back. What they saved stays in the Library.", "Cancel" and "Delete", in that order. Checking a second row changes the count to "2 selected".
4. With a list longer than the window and a row checked, after scrolling the list to its end the group is still inside the window and the row is still checked.
5. Cancel unchecks every row and removes the group.
6. Typing in the search box unchecks every row and removes the group; so does choosing another date.
7. Delete with two rows checked removes both rows without a reload, lowers the count on All by 2 and removes the group; `GET /conversations` no longer lists them; after a reload they are still gone.
8. After a delete no row of Recent shows a deleted conversation, without a reload (test in `apps/web/src/shell/ConversationsDelete.test.tsx`).
9. A deleted conversation that was open in the Assistant dock is no longer open there and its id is no longer in the browser's stored copy of the dock.
10. When the delete fails the rows stay in the list and stay checked, and the group reads "N selected" and "The conversations could not be deleted. Nothing was removed."; pressing Delete again when the Assistant answers removes them (same test file).

## Constraints

- The contract of the brief is not changed; identity headers as the other requests of the web client (ADR 0018). One request for the whole selection; all or nothing is the service's answer, the page never deletes one by one.
- All text exactly as the artboards write it. Never "chat".
- Use the piece of ticket 01 and the checkbox of `@helios/ui`; no hand-rolled markup, no dialog, no confirmation step.
- Nothing is logged with a name or a question.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Select-all. A menu on the row. Any change in `services/assistant` or in `packages/ui`. The Tasks page (ticket 03). Rename (epic 03). Opening a conversation from its row. The dark theme of these states (pending row 246).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; `apps/web/src/shell/ConversationsDelete.test.tsx` exists and covers acceptance 6, 8, 9 and 10.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
