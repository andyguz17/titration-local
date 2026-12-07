# The list of conversations

Slug: `conversations-page` · Created: 2026-11-23 · Branch: `feat/conversations-page` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/conversations-page` · Slot: 4 (web 5574, titration 5562, assistant 3400, hfs 5570)

## Request

`/analyze conversations-page`, the feature brief `docs/modules/00-shell/conversations-page/brief.md` (Shell, roadmap SH-8, depends on `shell-frame`, merged in #369).

## Understanding

A person presses See all beside Recent and gets a page with every conversation they had with the Assistant: its name, the first question and the date of the last message. They search by name or by what was asked, filter by date, change a name where it is read, and check one or several conversations to delete them, reading before they press that it cannot be undone. What a conversation saved, opening a conversation from its row and New conversation are drawn but wait for the modules that make them real.

## Scope

In:
- The Assistant's contract gains: a list with the first question, a search, a date range, pages and a total, with no cap of 200; rename; delete of one or several conversations. A decision record amends ADR 0018 and states that it reopens what ADR 0016 rejected.
- The page `/conversations`, reached from See all (now enabled): head, All with its count, search, date filter, the list newest first, loaded in stretches while the person scrolls.
- Rename in place (double click or the pencil on the row).
- Select one or several rows and delete them through the line at the foot of the page.
- No result, empty, loading, error, the Assistant not available, a failed delete, a failed rename.
- Tasks: a task whose conversation was deleted says so.

Out:
- Opening a conversation from its row, the Recent rows and New conversation (page head and menu): they stay disabled; `conversation-page` (module 01) enables them. Nothing is wired to the old Assistant dock (owner rule: paint disabled until live).
- What a conversation saved as links, and the Saved something and Nothing saved filters: the column is empty and the two filters are disabled until Analysis and Library record it. Nothing is derived from the Assistant's step links (owner, 2026-11-23: no stand-in data). Scenario S2 of the feature brief goes with those modules.
- Search across the product (pending row 212), the dark theme of these states (row 246), people and permissions (row 234): any member of the Organization sees, renames and deletes every conversation of the Organization, as the list already works.
- A release. The feature ends at its pull request.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | What does What it saved show while nothing records it? | The column stays with empty cells; Saved something and Nothing saved are disabled and carry no count | Owner: the product never lies and never invents temporary data |
| 2 | Opening a row and New conversation | The name is plain text (not a link); New conversation in the page head is disabled; the lede is "Every conversation you have had with the Assistant." (the sentence about opening one comes back with `conversation-page`) | Paint disabled until live |
| 3 | The cap of 200 | Gone. The page shows every conversation, loaded in stretches of 50 while the person scrolls; no "first N" text anywhere | Owner rejects visible caps |
| 4 | A task whose conversation was deleted | Under the task's origin the existing origin text stays, with no "Open the Conversation" action, followed by "Conversation · deleted, it can no longer be opened" (canvas T4) | Owner |
| 5 | Deleting one conversation | No menu on the row. Checking its row shows the same line with "1 selected" | Owner: three dots for two actions is noise |
| 6 | Rename | Double click on the name, or the pencil shown beside the name while the pointer is on the row (and on keyboard focus of the row's name), turns the name into a field. Enter or leaving the field saves; Esc leaves the name as it was. An empty name is not saved: the field stays open. Limit 120 characters. A name set by hand is never changed again by the Assistant's title rule. Renaming does not change the date of the last message | Owner (double click); the rest follows from it |
| 7 | Where the selection line sits | At the foot of the page, under a hairline, in view while the list scrolls: left "N selected" and "Deleted conversations cannot be brought back. What they saved stays in the Library."; right Cancel, then Delete (danger, trash icon). No box, no shadow, no tint. The filters keep working | Owner, after three rejected drawings |
| 8 | The date filter | A small menu on the control: Any time, Today, Last 7 days, Last 30 days, Older than 30 days; the chosen one shows on the control and is checked in the menu. It filters on the date of the last message. Today starts at local midnight; Last 7 days and Last 30 days are the last 7×24 and 30×24 hours; Older than 30 days is everything before that | Owner chose the short list |
| 9 | Deleting a conversation in which the Assistant is working | Its work is stopped and the conversation is deleted like any other | Owner |
| 10 | Deleting several | All or nothing: if one cannot be deleted none is, the line stays with "The conversations could not be deleted. Nothing was removed." (the first sentence in the danger colour) and the rows stay checked | Given; drawn S6 |
| 11 | Selection and filters | Changing the search or the date clears the selection, so a row that is not shown is never deleted. Cancel clears it. There is no select-all | Given; safest reading |
| 12 | The count on All | The total of conversations that match the current search and date; no count while loading, on error or when the Assistant is not available | Follows S8, S10 to S12 |
| 13 | Search | Case-insensitive, part of the name or of the first question; done by the Assistant service, not in the browser, because the list comes in stretches | Given |
| 14 | A failed rename | The field stays open with what was typed and "The name could not be saved." under it in the danger colour; Esc leaves the old name. Not drawn: pending row 247 | Existing wording pattern; redraw deferred |
| 15 | What is logged | `conversation.renamed` and `conversation.deleted` with the Organization id, the user id and the conversation ids. Never a name or a question (they can hold clinical text) | AGENTS.md rule 12 |
| 16 | After a delete or a rename elsewhere in the app | Recent shows the new name or loses the deleted rows without a reload; a deleted conversation that is open in the old Assistant dock closes there and leaves the browser's stored copy | Given |

## The contract (fixed here, written down by ticket `01-assistant-contract/01-decision-record`)

Identity headers and error shape as ADR 0018. Everything is scoped to the Organization of the request.

- `GET /conversations?q=&updatedFrom=&updatedTo=&cursor=&limit=` answers 200 `{ "conversations": [...], "total": <number matching q and the dates>, "nextCursor": <string or null> }`, newest `updatedAt` first. `q`: case-insensitive part of the title or of the first question. `updatedFrom` inclusive and `updatedTo` exclusive, ISO 8601 instants. `limit` 1 to 200, default 50. `cursor` is the `nextCursor` of the previous answer, opaque. Each entry keeps today's fields and gains `firstQuestion` (the question of its first turn, or null). A bad parameter answers 400 `invalid_request`. The cap of 200 conversations is gone; the body is an object, no longer an array, and every consumer changes in the same pull request.
- `PATCH /conversations/:id` with `{ "title": "<text>" }` answers 200 with the conversation's header. The title is trimmed; empty or longer than 120 characters answers 400 `invalid_title`; an unknown id answers 404 `conversation_not_found`. `updatedAt` does not change. From then on the title rule never replaces that title.
- `POST /conversations/delete` with `{ "ids": ["..."] }` (1 to 200 ids) answers 204. Every turn in progress in those conversations is stopped first; the conversations, their turns and their session state are removed in one transaction. An id that does not exist in the Organization answers 404 `conversation_not_found` and nothing is deleted; an empty or oversized list answers 400 `invalid_request`.
- Without a database the three answer as the existing endpoints do (`storeUnavailableOr`).

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/decisions` | Amendment of the Assistant's contract | `docs/decisions/0018-assistant-contract.md`, `0016-product-first-assistant-deferral.md` (lines 20-24), `0011-postgresql-for-service-persistence.md`, `0010-strands-harness-for-the-assistant.md`, `0005-cqrs-and-clean-boundaries.md` |
| `services/assistant` | List, rename, delete | `.agents/skills/backend/SKILL.md`; `services/assistant/src/conversation/` (`conversation.ts`, `conversation-store.ts`, `conversation-title.ts`, `conversation-request.ts`, `conversation.module.ts`, `list-conversations/`, `get-conversation/`, `stop-turn/`, `infrastructure/postgres-conversation-store.ts`, `infrastructure/turn-session-storage.ts`); `services/assistant/migrations/` (0001, 0003, 0004, 0014 as the precedent for removing a conversation); `services/assistant/test/conversation.e2e-spec.ts`; `services/assistant/README.md` |
| `apps/web` | Client, store, page, route, See all, Tasks origin | `.agents/skills/ui/SKILL.md`; `docs/design/modules/00-shell/brief.md` (walkthrough 5 to 9, Decision log v3); `docs/decisions/0013-web-app-architecture.md`; `apps/web/src/services/assistant/` (`assistant.contract.ts`, `index.ts`); `apps/web/src/stores/assistant.ts`, `assistant.types.ts`, `assistant.persist.ts`; `apps/web/src/shell/` (`entries.ts`, `pageKind.ts`, `router.tsx`, `RecentConversations.tsx`, `AllConversations.tsx`); `apps/web/src/pages/reports/ReportsLanding.tsx` and `apps/web/src/pages/analyses/` (`AnalysesLanding.tsx`, `AnalysesTable.tsx`) as the list pages to follow; `apps/web/src/pages/tasks/TaskDetail.tsx`, `useOpenableConversation.ts` |
| `packages/ui` | The selection line at the foot of the page; the name field of a row | `docs/decisions/0012-helios-ui-component-library.md`; `packages/ui/src/components/table/table.tsx` (`TableVirtualBody`), `list-search/`, `tabs/segmented.tsx`, `page-head/`, `form-controls/checkbox.tsx`, `empty/`, `primitives/skeleton.tsx`, `dropdown-menu/` |
| Design | The artboards are the visual source | `docs/design/mockups/conversation-first/project/Conversations*.dc.html` (S1 to S13), `Task-Origin-Deleted.dc.html` (T4), `conversation-first.css` (section of 2026-11-23) |

Rules that bind every ticket: AGENTS.md 1, 2, 8, 9 (Assistant, Conversation, Organization; never "chat"), 10, 11, 12, 13, 19, 20. The web serves `@helios/ui` from `packages/ui/dist`: a ticket that changes `packages/ui` builds it.

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-assistant-contract` | The Assistant lists with the first question, a search, dates and pages, renames and deletes, verified with requests | 4 |
| `02-page` | See all opens Conversations: every conversation, the search, the date filter, and each state as drawn | 4 |
| `03-rename` | A name is changed where it is read and shows in the list and in Recent | 1 |
| `04-select-and-delete` | One or several conversations are checked and deleted from the line at the foot; a task says its conversation was deleted | 3 |

## Design gaps recorded

Committed on `feat/conversations-page` (`docs(design): pending rows raised by /analyze conversations-page`): Shell brief v3 and canvas version 45 (S1 to S13, T4); rows 213 and 214 narrowed; row 245 (what waits for Conversation, Analysis and Library), row 246 (dark theme of these states), row 247 (the failed rename is not drawn).

## Open questions

None. The briefing does not end with open questions.
