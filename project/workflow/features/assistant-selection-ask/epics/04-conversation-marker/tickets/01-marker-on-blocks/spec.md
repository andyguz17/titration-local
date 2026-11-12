# Ticket 01 · Marker on blocks

Feature: `assistant-selection-ask` · Epic: `04-conversation-marker` · Size: M · Depends on: `02-selection-context-and-starters/01-turn-selection-contract`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/assistant-selection-ask/brief.md` (decision 4)
- `docs/design/modules/00-shell/brief.md`, point 7 ("Each block shows a ✦ 2 marker when chats exist about it"; row 42 renames to Conversations)
- `docs/design/modules/02-analysis/brief.md`, point 4 (the list row: "✦ N when chats exist"; "Not in document at the right edge of the row (where ✦ N sits on other rows)") and "The ✦ N marker sits on the block row in the Editor list and on the block in Document"
- `docs/design/mockups/shell/Select-Text.dc.html` (marker "2" unfilled in the block head of "Weekly pending rate") and `Select-Chart.dc.html` (filled)
- `docs/design/mockups/design-system/components/SelectionAsk/README.md` (`✦ N … filled (--on) when a chat of the open assistant is about it`)
- `AGENTS.md` (rules 1, 2, 8, 9, 10, 12)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/src/components/selection-ask/selection-ask.tsx` (`ConversationMarker`: `count`, `open`, accessible name "N Assistant conversations[, open]")
- `apps/web/src/pages/analyses/BlockList.tsx` (rows, the "Not in document" position, `useAskedBlockId`), `apps/web/src/pages/analyses/askedBlock.ts`, `apps/web/src/stores/assistant.question.ts` (`askedBlockOf`: the existing derivation from conversations to a block, the pattern to follow), `apps/web/src/pages/analyses/AnalysisDocument.tsx` (`DocumentSectionTitle`)
- `apps/web/src/stores/assistant.ts` (`loadConversations`, `conversations`, `activeId`), `apps/web/src/services/assistant/assistant.contract.ts` (`ConversationSummary.selection`, ticket 02/01)

## Requirement

Blocks show how many Conversations are about them.

- A derivation `conversationsAboutBlock(conversations, blockId)` in `apps/web/src/stores/` (next to `askedBlockOf`) returns the Conversations whose `selection.id` equals the block id, whatever the kind. A hook `useBlockConversationCounts(analysisId)` under `apps/web/src/pages/analyses/` returns `{ counts: Record<blockId, number>, openBlockId: string | null }`, where `openBlockId` is the block of the Conversation that is active in the dock (its `selection.id`), or `null`. The hook makes sure the summaries are loaded when the Analysis pages mount with the Assistant enabled (`loadConversations`, once), as the dock does when it opens.
- Editor list: each row whose block has a count above zero renders `ConversationMarker` with `count` at the right edge of the row, and `open` when `openBlockId` is that block. Rows that show "Not in document" keep it; on those rows the marker, when any, sits before it (the Analysis brief gives that edge to one or the other; both present is the only honest state and is recorded in pending row 130).
- Document: each section head (`DocumentSectionTitle`) of a block with a count renders the same marker after the title.
- The marker shows nothing when the count is zero and renders nothing at all when the Assistant is disabled.
- Clicking the marker is ticket 02; in this ticket the marker is a button that does nothing yet (the library renders a button) and has the accessible name the library gives it.
- The counts update when `conversations` in the store change (a new Conversation started from a selection and sent appears without reload once `loadConversations` ran again; the dock already reloads after a turn, keep that behaviour).

## Acceptance

1. Given two Conversation summaries with `selection.id` `tests-pending-at-discharge-b6` and none for b8, when the Editor list renders with the Assistant enabled, then the row "Weekly pending rate" has a button with accessible name "2 Assistant conversations" and the row "Interpretation and recommended interventions" has none.
2. Given the same, when the Document renders, then the section head "Weekly pending rate" has the same button and the other heads have none.
3. Given one of those Conversations is active in the dock, then the marker's accessible name is "2 Assistant conversations, open"; when the tab closes, it is "2 Assistant conversations".
4. Given a block not in the document with one Conversation, when the Editor list renders, then its row shows both the marker ("1 Assistant conversation") and "Not in document".
5. Given the Assistant disabled, then no marker renders anywhere.
6. Given the Analysis page mounts and no summaries are loaded, then `GET /conversations` is requested once.
7. `pnpm --filter @titration/web test` passes with tests whose titles contain `conversation marker`; `check` is green; the ui skill checks pass.

## Constraints

- `ConversationMarker` from `@helios/ui`; no parallel component, no custom CSS. If `ListDetailItem` or `DocumentSectionTitle` has no slot for it, place it as a child at the position the artboards show and report it; do not restyle.
- Vocabulary: "Assistant conversations" in the accessible name (library default), never "chats".
- Never log labels or excerpts.

## Out of scope

- Clicking the marker (ticket 02). Markers on Report pages. Counting Conversations that were about a block in a different way (page-head Ask, "Add a block after"): only `selection.id` counts.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
