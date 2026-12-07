# Ticket 03 · Shortcuts mode and G sequences

Feature: `shell-frame` · Epic: `04-palette` · Size: M · Depends on: `04-palette/02-ask-row-and-items`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` (Scope: shortcuts mode; Scenario S5)
- `docs/design/modules/00-shell/brief.md` "Walkthrough and why" point 10 (shortcuts list, three groups) and point 11
- `/home/andres/Helios/titration/.claude/workflow/features/shell-frame/brief.md` (decisions 5 and 6)
- `docs/design/mockups/shell/Shortcuts.dc.html` (the fourteen rows, key caps, group titles)
- `packages/ui/src/components/kbd/` (`Kbd`, `KbdGroup`), `packages/ui/src/components/command/command.tsx` (`CommandShortcut`, `CommandGroup`)
- `apps/web/src/shell/Palette.tsx`, `apps/web/src/shell/shortcuts.ts`, `apps/web/src/shell/platform.ts`, `apps/web/src/stores/palette.ts`

## Requirement

A shortcuts catalogue `shell/shortcut-list.ts` holds the fourteen drawn shortcuts in three groups with their key sequences, as `Shortcuts.dc.html` draws them: Everywhere (Ask or search Mod K; Ask about the selection Mod I; Open or close the assistant Mod J; Go to Home G H; Go to Analyses G A; Go to Reports G R; Show shortcuts ?), In the assistant (Commands /; Add context @; Back to the page Esc), In an analysis (Run the selected block Mod Enter; Next proposed change ]; Accept the proposed change Mod Y; Save a version Mod S). "Mod" renders through the platform helper as "Ctrl" or "⌘". When the palette store's `mode` is `"shortcuts"`, the dialog shows these three groups with `Kbd` caps instead of commands, no input filtering (the input may be hidden or read-only with the title "Keyboard shortcuts"), and Escape closes it. The global handler in `shell/shortcuts.ts` gains: `?` when the event target is not an `input`, `textarea`, `select` or `contenteditable` opens shortcuts mode; G followed within one second by H, A or R (same target rule, no modifier) navigates to Home, Analyses, Reports; the pending G is cleared by any other key or after the second. Bindings for ⌘I, ⌘J, the assistant and analysis groups are listed but not bound (their features bind them later, in this same file).

## Acceptance

1. Given focus on the body, when the person presses `?`, then the dialog opens titled "Keyboard shortcuts" with the groups Everywhere, In the assistant, In an analysis in that order and fourteen rows with the labels above; on Windows the caps read "Ctrl" where the artboard draws ⌘ (unit test with the platform helper mocked for mac shows "⌘").
2. Given the open user menu, when "Keyboard shortcuts" is activated, then the same shortcuts dialog opens.
3. Given the shortcuts dialog, when Escape is pressed, then it closes and focus returns to the previously focused element.
4. Given focus in the palette's input or any text field, when `?` is typed, then the character is typed and no dialog opens.
5. Given focus on the body on Home, when the person presses G then A, then the URL is `/analyses` and the head reads "Analyses"; G then R gives `/reports`; G then H gives `/`; G, a pause over one second, then A does nothing (unit test on the handler with a fake clock).
6. Given the catalogue, when it is read in a test, then it has exactly fourteen entries and the Everywhere group's first entry uses the modifier token.

## Constraints

- One catalogue; the user menu's "?" cap and the topbar's "Mod K" caps come from the same platform helper.
- Library `Kbd`/`KbdGroup` for caps; no hand-rolled `<kbd>`.
- Labels exactly as drawn (sentence case, "Open or close the assistant", "Save a version"); Assistant vocabulary (rule 9).
- The handler stays the single key listener of the app; later bindings are added to it.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Binding ⌘I, ⌘J, /, @, ⌘Enter, ], ⌘Y, ⌘S (their features); a sidebar shortcut; customising shortcuts.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check`, `test` and `build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
