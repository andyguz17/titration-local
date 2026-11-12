# Ticket 01 · Selection registry

Feature: `assistant-selection-ask` · Epic: `01-selection-bar` · Size: S · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/assistant-selection-ask/brief.md` (decisions 1, 2, 6 and the "given" paragraph)
- `docs/modules/00-shell/assistant-selection-ask/brief.md`, "Contracts and data"
- `AGENTS.md` (rules 1, 2, 8, 9, 11, 12)
- `.agents/skills/ui/SKILL.md`, "Where code lives" and the three boundary rules
- `apps/web/README.md`
- `apps/web/src/stores/palette.ts` and `apps/web/src/stores/palette.test.ts` (a small zustand store with register and unregister by source, the pattern to follow)
- `apps/web/src/stores/assistant.types.ts`

## Requirement

A zustand store `useSelectionStore` in `apps/web/src/stores/selection.ts` that is the one place every page writes the current selection to and the one place the Shell reads it from. It holds:

- `kinds`: the selection kinds registered so far, each with the slots its bar admits: `{ ask: true, comment: boolean, assign: boolean }`. `registerKind(kind, { comment, assign })` adds or replaces one; registering the same kind twice with the same flags is a no-op. Any kind string is accepted (`^[a-z][a-z0-9-]{0,39}$`); the two kinds this feature registers are `text` and `chart-point`.
- `current`: the current selection or `null`: `{ kind, id, label, excerpt, anchor }` where `id` is the id of the component selected (a block id), `label` is what the composer chip reads ("Selected text", "W13 · 19.9%"), `excerpt` is the text that goes to the Assistant (at most 500 characters, trimmed; the registering page is responsible for the cut) and `anchor` is `{ top, left, bottom, right }` in viewport pixels where the bar must sit.
- `setSelection(selection)`: replaces `current`; a selection of an unregistered kind is refused (stays unchanged) and logged once at `warn` through the app's logger with the kind only.
- `clearSelection()`: `current` becomes `null`.
- `moveAnchor(anchor)`: updates only the anchor of `current` (scroll and resize), no-op when `current` is `null`.

Exported types `Selection`, `SelectionKind`, `SelectionSlots`, `SelectionAnchor` from `apps/web/src/stores/selection.types.ts`, so later tickets, pages and the assistant store import them without importing the store.

## Acceptance

1. Given no kind registered, when `setSelection({ kind: "text", … })` is called, then `current` stays `null`.
2. Given `registerKind("text", { comment: false, assign: false })`, when a text selection is set, then `current` equals it and `kinds.text` reads `{ ask: true, comment: false, assign: false }`.
3. Given a current selection, when `moveAnchor` is called, then only `anchor` changes; when `clearSelection` is called, then `current` is `null`.
4. Given a registered kind, when it is registered again with other flags, then the flags are replaced.
5. `pnpm --filter @titration/web test` passes with tests whose titles contain `selection registry`; `pnpm --filter @titration/web check` is green.

## Constraints

- Vocabulary (AGENTS.md rule 9): Assistant, Conversation; never "chat". "Selection" and "selection kind" are the words of the briefs.
- Nothing is persisted: the store lives in memory only.
- Services never import React; stores never call the HTTP client (`apps/web/src/shell/boundary.test.ts`).
- The excerpt may contain clinical text: never log it, never log the label; log kinds and ids only.

## Out of scope

- Any component, any page registering a selection, any shortcut (tickets 02 and 04).
- Sending the selection to the service (epic 02).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
