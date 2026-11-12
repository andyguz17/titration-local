# Ticket 02 · Dock in the Shell

Feature: `assistant-panel` · Epic: `01-dock-and-list` · Size: M · Depends on: `01-dock-and-list/01-assistant-store`

## Read first

- `docs/modules/00-shell/assistant-panel/brief.md` (sections "Outcome", "Behaviour")
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-panel/brief.md` (decisions 1 and 3)
- `docs/design/modules/00-shell/brief.md` ("Walkthrough and why" point 5, "States")
- `docs/design/mockups/shell/Assistant-Tabs.dc.html` (head and dock)
- `docs/design/05-pending.md` rows 42 and 63
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/0013-web-app-architecture.md`
- `apps/web/src/shell/Shell.tsx`, `apps/web/src/shell/Palette.tsx` (Ask row, about line 81), `apps/web/src/stores/palette.ts` (`ask`), `apps/web/src/shell/PaletteShortcuts.tsx`, `apps/web/src/shell/shortcut-list.ts` ("Open or close the assistant")
- `packages/ui/src/components/assistant-panel/assistant-panel.tsx` (`AssistantPanel`, `AssistantHeader`, `AssistantWiden`, `AssistantClose`, `AssistantBody`, `AssistantAllConversations`)
- `packages/ui/src/screens/shell-shell-dark-rail.screen.tsx` (reference composition)
- `apps/web/src/theme.css` (`--assistant-width` 460px, `--assistant-wide-width` 640px)

## Requirement

The Shell renders the library's `AssistantPanel` docked on the right, beside the page (the page area narrows; nothing is covered), driven by the assistant store:

- Open state and width come from the store (`open`, `width`). Make wider toggles between `normal` and `wide`; Close assistant closes the dock.
- Ctrl+J (⌘J on macOS, by the platform rule of pending row 63) toggles the dock from any page, wired where the other Shell shortcuts are.
- The palette's Ask row with empty text closes the palette and opens the dock on the All conversations list. The hand-off of typed text is ticket `02-ask-and-unavailable/04-palette-ask-handoff`; this ticket only opens the dock. The topbar Ask field keeps opening the palette.
- The head shows the All conversations toggle, the tab strip (empty for now), New conversation, Make wider and Close assistant, as the library draws them. New conversation is wired in `02-ask-and-unavailable/03-conversation-tabs`.
- With no active conversation, the body is the place where `03-all-conversations-list` puts the list.

## Acceptance

1. Pressing Ctrl+J on Home opens a region named "Assistant" at the right edge, 460 px wide, and the page content is still visible to its left.
2. Make wider changes the width to 640 px; pressing it again returns to 460 px.
3. Close assistant hides the region; Ctrl+J shows it again with the last width.
4. Ctrl+K, then the Ask row with empty text: the palette closes and the region named "Assistant" is visible.
5. Reloading with the dock open and wide shows it open and wide; reloading with it closed keeps it closed.
6. The topbar Ask field still opens the palette.
7. No label, tooltip or accessible name in the dock contains "chat".

## Constraints

- Library parts only; no hand-rolled `aside`, `button` or `nav` in the app (ui skill; the grep check enforces it). A gap in a library part is fixed in `packages/ui` with its fidelity check, never restyled in the app.
- Page, store, service layering of ADR 0013; only `shell/` imports react-router.
- Vocabulary (rule 9).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Tabs, New conversation behaviour, the list contents, the composer.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No logs (no protected health information, no secrets).
- Nothing committed; the report lists the files touched.
