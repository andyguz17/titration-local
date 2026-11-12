# Ticket 03 · All conversations list

Feature: `assistant-panel` · Epic: `01-dock-and-list` · Size: M · Depends on: `01-dock-and-list/01-assistant-store`, `01-dock-and-list/02-dock-in-shell`

## Read first

- `docs/modules/00-shell/assistant-panel/brief.md` (sections "Scope", "States")
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-panel/brief.md` (decisions 4 and 5)
- `docs/design/mockups/shell/Assistant-History.dc.html` (list layout; its "chat" words are replaced per pending row 42)
- `docs/design/05-pending.md` rows 42, 64, 67, 68
- `AGENTS.md` (rules 1, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/src/components/conversation-list/conversation-list.tsx` (`ConversationList`, `ConversationListSearch`, `ConversationListSection`, `ConversationListItem`), `packages/ui/src/components/empty/empty.tsx`
- `apps/web/src/stores/assistant.ts` (ticket 01), `apps/web/src/shell/entries.ts` (page labels)

## Requirement

With no active conversation the dock body shows the All conversations list, built from library parts and the assistant store:

- Search field "Search conversations", filtering rows by title, case-insensitive, as the person types.
- Section "On this page": conversations whose origin path is the current page. Section "Elsewhere": the rest. Each section heading carries its count; an empty section is not shown. Rows in a section are ordered by last activity, newest first.
- Row: the title. When: "open · HH:MM" (24 h, local time of last activity) for a conversation open as a tab, otherwise the age of the last activity ("now" under a minute, then "N min", "N h", "N d", "N w"). Meta: "<origin page label> · N messages" ("1 message" when singular), N being the number of turns.
- Choosing a row calls `openConversation(id)`.
- No conversations at all: the library `Empty` inside the list with the title "No conversations yet" and the description "Ask about the page you are on and the conversation appears here."; the search field stays visible.
- A search with no match: the `Empty` with the title "No conversations match" and no description.
- Footnote under the list: "Conversations are kept in this browser for each Organization, the latest 50."

## Acceptance

1. On a first visit (storage cleared) the open dock shows "Search conversations", "No conversations yet", the description and the footnote, and no section heading.
2. With conversations present, the rows show title, when and meta as specified, under the correct section, with counts.
3. Typing part of a title filters the rows; text that matches nothing shows "No conversations match".
4. Component tests in `apps/web` cover sections, the when format, singular and plural meta, the empty and no-match states, and choosing a row.

## Constraints

- Library parts only; any gap in `ConversationList` or `Empty` is fixed in `packages/ui` with its fidelity check.
- Vocabulary (rule 9); copy exactly as written above (pending rows 64, 67, 68).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Deleting, renaming or pinning conversations; searching inside turns.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No logs (no protected health information, no secrets).
- Nothing committed; the report lists the files touched.
