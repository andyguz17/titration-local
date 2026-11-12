# Ticket 02 · Marker opens the grouped list

Feature: `assistant-selection-ask` · Epic: `04-conversation-marker` · Size: M · Depends on: `04-conversation-marker/01-marker-on-blocks`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/assistant-selection-ask/brief.md` (decision 4)
- `docs/design/05-pending.md`, rows 74, 117 (All conversations groups "On this analysis N / Elsewhere N") and 128 (this feature: the marker opens the list grouped on the block)
- `AGENTS.md` (rules 1, 2, 8, 9, 10)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/shell/AllConversations.tsx` (the two sections and how a Conversation is matched to "On this analysis"), `apps/web/src/shell/AllConversations.test.tsx`
- `apps/web/src/stores/assistant.ts` (`showAll`, `openDock`, `openConversation`, `activeId`)
- `packages/ui/src/components/conversation-list/conversation-list.tsx` (`ConversationListSection` with `label` and `count`)
- `apps/web/src/pages/analyses/BlockList.tsx`, `AnalysisDocument.tsx` (the markers from ticket 01)

## Requirement

Clicking "✦ N" finds the Conversations about that block.

- The assistant store gains `showConversationsAbout({ id, title })`: opens the dock, shows All conversations (`activeId` null) and sets a `listFocus` `{ blockId, title }`.
- All conversations, while `listFocus` is set, renders its first section with label "On <block title>" and the count of the Conversations whose `selection.id` is that block, listing exactly them; the second section "Elsewhere" lists every other Conversation (including the analysis's other ones). The search box keeps filtering inside both sections.
- `listFocus` is cleared when a Conversation is opened from the list, when the dock is closed, when the person navigates to another page, or when All conversations is reached again through the header's All conversations control; then the list shows the usual grouping ("On this analysis / Elsewhere", or "On this page / Elsewhere").
- The markers of ticket 01 call `showConversationsAbout` with the block's id and title on click. Keyboard: the marker is a button, so Enter and Space work by default.

## Acceptance

1. Given two Conversations about block b6 and one about the analysis without a selection, when the marker on "Weekly pending rate" is clicked, then the dock is open on All conversations, the first section reads "On Weekly pending rate" with count 2 and those two items, and "Elsewhere" lists the third.
2. Given that list, when one of the two is clicked, then that Conversation opens; when All conversations is opened again from the header, then the sections read "On this analysis" and "Elsewhere" as before.
3. Given the grouped list is shown, when the person navigates to `/analyses`, then the next time the list shows it is grouped the usual way.
4. Given the grouped list, when the search box filters by a word, then only matching items remain in both sections.
5. `pnpm --filter @titration/web test` passes with tests whose titles contain `grouped on the block` or `marker opens`; `check` is green.

## Constraints

- Only `ConversationList*` parts; the grouped state reuses the existing two-section layout (pending row 128 records that nothing new is drawn).
- Vocabulary: "On <title>", "Elsewhere", "All conversations"; never "chats", never "filter" in copy.
- No new HTTP request: the summaries already loaded are enough.

## Out of scope

- Reopening N tabs at once. Markers or lists on Report pages.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
