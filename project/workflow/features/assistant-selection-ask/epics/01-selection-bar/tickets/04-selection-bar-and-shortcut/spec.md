# Ticket 04 · Selection bar and shortcut

Feature: `assistant-selection-ask` · Epic: `01-selection-bar` · Size: M · Depends on: `01-selection-bar/02-text-selection-registered`, `01-selection-bar/03-conversation-about-selection`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/assistant-selection-ask/brief.md` (decisions 1, 6 and the "given" paragraph)
- `docs/design/modules/00-shell/brief.md`, points 7 and 10 (shortcuts)
- `docs/design/mockups/shell/Select-Text.dc.html`: the bar `.sel-ask` just under the selected sentence, inside the block; copy "Ask" and the kbd
- `docs/design/mockups/design-system/components/SelectionAsk/README.md` ("Don't open a popover with the answer or add a second selection menu")
- `AGENTS.md` (rules 1, 2, 8, 9, 10, 12)
- `.agents/skills/ui/SKILL.md` (the checks: no raw `<button>`, no hex)
- `packages/ui/src/components/selection-ask/selection-ask.tsx` (`SelectionToolbar`, `SelectionToolbarAction`, `SelectionAsk`, `preserveSelection`, `shortcut`) and its stories
- `apps/web/src/shell/shortcuts.ts`, `apps/web/src/shell/shortcuts.test.ts`, `apps/web/src/shell/shortcut-list.ts`, `apps/web/src/shell/platform.ts` (`modKey`)
- `apps/web/src/shell/Shell.tsx` (where the dock and the palette are mounted)
- `apps/web/src/stores/selection.ts`, `apps/web/src/stores/assistant.ts` (`askAbout`, ticket 03)

## Requirement

The Shell renders the selection bar. A component `SelectionBar` in `apps/web/src/shell/`, mounted once in the Shell next to the dock, reads the registry: while `current` is set and the Assistant is enabled it renders the library's `SelectionToolbar` positioned at the anchor: its top edge 6 px under `anchor.bottom`, its left edge at `anchor.left`, both clamped so the bar stays inside the viewport. It contains the Ask slot (`SelectionAsk`, label "Ask", shortcut from `modKey` so it reads "⌘I" on macOS and "Ctrl I" elsewhere, `aria-keyshortcuts` "Meta+I"/"Control+I" accordingly) and, only when the selection's kind admits them (registry `kinds[kind].comment` / `.assign`), a Comment and an Assign slot rendered disabled with the accessible names "Comment" and "Assign" (nobody admits them in this feature, so they never render; the slots exist so Tasks only flips the flags). The bar keeps the selection when clicked (`preserveSelection`). Clicking Ask calls `askAbout(currentPage, current)` and clears the registry.

`shortcuts.ts` binds Mod+I: when the Assistant is enabled and the registry has a selection, it prevents the browser default and does the same as clicking Ask; otherwise it does nothing and lets the key through. The editable-target guard does not apply (the selection is in the page, never in a field). `shortcut-list.ts` already lists "Ask about the selection" with Mod+I; keep it.

When the Assistant is disabled the bar never renders and the shortcut is not bound.

## Acceptance

1. Given the Document of `tests-pending-at-discharge` and the Assistant enabled, when a sentence of block b8's prose is selected, then a button named "Ask" with the shortcut keys is visible, positioned under the selection, and nothing else appears.
2. Given the bar is shown, when the person clicks "Ask", then the dock opens on a new Conversation with the chip "Selected text" and the composer focused, and the bar is gone.
3. Given a selection, when Control+I (Meta+I on macOS) is pressed, then the same as 2; given no selection, then nothing happens and the event is not prevented.
4. Given the bar is shown, when the selection collapses, then the bar is gone.
5. Given the Assistant disabled, then no bar renders for a selection and Control+I does nothing.
6. The ui skill checks pass: no raw `<button>`/`<kbd>` in `apps/web/src` outside `render={`, no hex colours.
7. `pnpm --filter @titration/web test` passes with tests whose titles contain `selection bar`; `check` is green.

## Constraints

- Only library parts: `SelectionToolbar`, `SelectionToolbarAction`, `SelectionAsk`, `Kbd`. Positioning is the only CSS the app adds (inline `top`/`left` from the anchor).
- The bar is not a popover and never shows content; the answer is in the Assistant (SelectionAsk README).
- Light and dark, keyboard reachable: the Ask button can receive focus with Tab after the selection is made.
- Vocabulary: "Ask", never "Chat"; "Assistant".

## Out of scope

- Comment and Assign behaviour (Tasks). Chart points (epic 03). Starters by kind (epic 02).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
