# Ticket 03 · Conversation about a selection

Feature: `assistant-selection-ask` · Epic: `01-selection-bar` · Size: M · Depends on: `01-selection-bar/01-selection-registry`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/assistant-selection-ask/brief.md` (decision 5 and the "given" paragraph on the chip)
- `docs/design/modules/00-shell/brief.md`, points 4 and 7
- `docs/design/mockups/shell/Select-Text.dc.html`: the dock tabs ("Selected text" active), the composer "On [Selected text ×]" with the remove button's accessible name "Remove Selected text from context"
- `docs/design/mockups/shell/Select-Chart.dc.html`: the composer "On [W13 · 19.9% ×]"
- `AGENTS.md` (rules 1, 2, 8, 9, 10, 12)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/stores/assistant.ts` (`newConversation`, `startAsking`, `composerRequest`, `contextOf`), `apps/web/src/stores/assistant.types.ts`
- `apps/web/src/shell/AssistantComposer.tsx` (`ComposerContext`, the page chip), `apps/web/src/shell/AssistantTabs.tsx`, `apps/web/src/shell/AssistantDock.test.tsx`
- `packages/ui/src/components/context-chip/context-chip.tsx` (`ContextChip`, `ContextChipRemove`)
- `apps/web/src/stores/selection.types.ts` (ticket 01)

## Requirement

A Conversation can be about a selection. The assistant store gains:

- `askAbout(page, selection)`: opens the dock on a new Conversation whose local record carries `selection` (`kind`, `id`, `label`, `excerpt`, taken from the registry's `current` at that moment; no anchor), sets `activeId` to it and requests composer focus (`composerRequest`), exactly like `startAsking` does without a draft.
- `detachSelection(conversationId)`: removes the selection from that Conversation.
- A Conversation keeps its selection while it is open; a new Conversation started any other way has none. The selection of a Conversation is local state (summaries from the service will carry it in epic 02; until then it lives in the store only).

The composer, when the active Conversation has a selection, reads "On" followed by a `ContextChip` with the selection's label and a `ContextChipRemove` whose accessible name is "Remove <label> from context"; clicking it calls `detachSelection`, after which the composer shows the page chip as today. The tab of a Conversation with a selection and no turn yet is titled with the label ("Selected text", "W13 · 19.9%"); after its first turn the title is the service's, as for any Conversation.

Turns sent from a Conversation with a selection do not yet carry it (epic 02, ticket 01 adds `context.selection`). This ticket must leave `contextOf` ready to receive it: the selection is passed to `ask`/`askHere` through the Conversation's record, not through the page.

## Acceptance

1. Given the registry holds a text selection, when `askAbout(page, current)` is called, then the dock is open, a new Conversation is active, its `selection` equals the registry's current without `anchor`, and `composerRequest` asks for focus.
2. Given that Conversation is active, when the composer renders, then it reads "On", a chip "Selected text" and a button named "Remove Selected text from context"; the tab reads "Selected text".
3. Given that Conversation, when the remove button is clicked, then the chip reads the page label (for example "On Tests Pending at Discharge · Document"), no remove button is shown, and the Conversation's `selection` is `null`.
4. Given a Conversation opened with `newConversation(page)`, then it has no selection and the composer is unchanged from today.
5. `pnpm --filter @titration/web test` passes with tests whose titles contain `about a selection`; `check` is green.

## Constraints

- Use `ContextChip` and `ContextChipRemove` from `@helios/ui`; no parallel component, no custom CSS.
- Vocabulary: Conversation, Assistant; the chip reads exactly the label; "On" stays the word before the chip (Shell brief point 4).
- The selection's `excerpt` is never logged.
- Do not change the turn contract or the service in this ticket.

## Out of scope

- The bar, the shortcut (ticket 04); sending the selection (epic 02); starters by kind (epic 02, ticket 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
