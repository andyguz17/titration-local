# Ticket 03 · Conversation tabs

Feature: `assistant-panel` · Epic: `02-ask-and-unavailable` · Size: M · Depends on: `02-ask-and-unavailable/02-composer-and-context-chip`, `01-dock-and-list/03-all-conversations-list`

## Read first

- `docs/modules/00-shell/assistant-panel/brief.md` (sections "Scope", "Behaviour")
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-panel/brief.md` (decision 3, "Given by the repo" row: tab × closes the tab only)
- `docs/design/mockups/shell/Assistant-Tabs.dc.html` (tab strip, × on each tab, All conversations toggle)
- `docs/design/05-pending.md` rows 42 and 66
- `AGENTS.md` (rules 1, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/src/components/assistant-panel/assistant-panel.tsx` (`AssistantAllConversations`, `AssistantConversationTabs`, `AssistantConversationTab`, `AssistantTabClose`, `AssistantNewConversation`)
- `apps/web/src/stores/assistant.ts`

## Requirement

The panel head shows the open conversations as tabs and drives the store:

- One tab per open conversation, in order, labelled with the conversation title; the active one is selected.
- New conversation: `newConversation` with the current page as origin; the new tab is active, the document is empty and the composer has focus.
- Choosing a tab makes it active; the body shows that conversation.
- A tab's × closes the tab (`closeTab`); the conversation stays in All conversations. Closing the active tab activates the neighbour as the store decides, or shows the list when no tab remains.
- The All conversations toggle shows the list (`showAll`) and is pressed while the list shows; choosing a row in the list opens that conversation as a tab, or selects its tab if already open.
- After a reload, the tabs, their order and the active one are as before (persisted by the store).

## Acceptance

1. New conversation adds an active tab titled "New conversation" with an empty document and a focused composer; after the first question the tab carries the question's title.
2. With two tabs, choosing the first shows its turns; × on the second removes it and the conversation is still listed in All conversations without "open ·".
3. Choosing a closed conversation in the list reopens it as the active tab.
4. Closing the last tab shows the All conversations list with the toggle pressed.
5. A reload keeps tabs, order and active tab.
6. Component tests cover the tab strip against the store (open, switch, close, reopen from the list).

## Constraints
- The × shows on the selected tab only, as drawn (mockup Assistant-Tabs.dc.html, library `AssistantTabClose`). Do not change `packages/ui` to show it on other tabs.

- Library parts only; a gap is fixed in `packages/ui` with its fidelity check.
- Vocabulary (rule 9).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Deleting or renaming conversations, reordering tabs by drag.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No logs (no protected health information, no secrets).
- Nothing committed; the report lists the files touched.
