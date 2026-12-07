# Ticket 02 · Ask row and items

Feature: `shell-frame` · Epic: `04-palette` · Size: S · Depends on: `04-palette/01-palette-dialog-and-commands`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` (Scope: Items registry, the always-last "Ask the assistant: <typed text>" row; States: Empty, Unavailable; Scenario S5)
- `docs/design/modules/00-shell/brief.md` "Walkthrough and why" point 3 (free text never dead-ends)
- `docs/design/mockups/shell/Ask-Bar.dc.html` (Items group, Ask row)
- `packages/ui/src/components/command/command.tsx` (`CommandPaletteAsk`, `CommandGroup`, `CommandItem`; how cmdk filtering treats a row that must always show, `forceMount` or `value` tricks)
- `apps/web/src/shell/Palette.tsx`, `apps/web/src/stores/palette.ts`

## Requirement

The palette store gains an items registry and the handover: `items: PaletteItem[]` where `PaletteItem` is `{ id, label, group?: string, icon?, run: () => void }`, `registerItems(source: string, items)` and `unregisterItems(source)` so other modules fill and clear their items; `lastAsk: string | null` and `ask(text)` that stores the text and closes the palette. The palette renders an "Items" group after Commands only when the registry is not empty; items filter like commands and `run()` on Enter. The last row is always the library `CommandPaletteAsk` reading "Ask the assistant: <typed text>" (with an ellipsis "…" when nothing is typed); it is never filtered out, is last whatever the text, and Enter on it calls `ask(text)`. With text that matches no command and no item, the Ask row is the only row and is selected, so Enter hands over. No `CommandEmpty` message is shown.

## Acceptance

1. Given the open palette with no text, when the rows are read, then the last row reads "Ask the assistant: …" and no "Items" heading is present.
2. Given the open palette, when the person types "which analyses ran today", then no command row is visible, the only row reads "Ask the assistant: which analyses ran today", and Enter closes the palette with `lastAsk` equal to that text (unit test on the store plus the visible behaviour).
3. Given the open palette, when the person types "sour", then the rows are Sources and, last, "Ask the assistant: sour".
4. Given a test that registers two items under source "test", when the palette renders, then an "Items" group with those two rows appears between Commands and the Ask row, and `unregisterItems("test")` removes the group.
5. Given `lastAsk` set, when the app renders, then nothing on screen shows it (the Assistant is absent; the handover is stored only).

## Constraints

- Do not modify `packages/ui` for this ticket. Compose the library's command parts as they are; the validation reads row texts with key caps and shortcut hints removed, so the library's `Enter` hint may stay as rendered.

- Library parts only (`CommandPaletteAsk`); if cmdk filtering cannot keep the row last, fix it in `packages/ui` and report it; do not restyle in the app.
- Vocabulary: "Ask the assistant" exactly; never "chat" (rule 9).
- The registry API is the contract other modules will use; name it as above and export its types from `stores/palette.ts`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any item registered by this feature (none exists); sending the text anywhere; `task:` prefix; the `/` slash menu.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check`, `test` and `build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
