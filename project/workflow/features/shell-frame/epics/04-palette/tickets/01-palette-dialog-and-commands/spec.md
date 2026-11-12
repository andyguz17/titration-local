# Ticket 01 · Palette dialog and commands

Feature: `shell-frame` · Epic: `04-palette` · Size: M · Depends on: `03-topbar-and-menu/02-user-menu`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` (Scope: the ⌘K palette; Components: Palette; Scenario S4)
- `docs/design/modules/00-shell/brief.md` "Summary" (the palette is the only modal-like surface), "Walkthrough and why" points 3 and 4 (Commands, Items, Ask row, footer hint "Type / for assistant commands")
- `docs/design/mockups/shell/Ask-Bar.dc.html` (the palette with the three groups; command wording)
- `docs/design/01-design-system.md` §4.1 (CommandPalette)
- `packages/ui/src/components/command/command.tsx` (`CommandDialog`, `CommandInput`, `CommandList`, `CommandGroup`, `CommandItem`, `CommandEmpty`, `CommandShortcut`, `CommandPaletteFooter`, `CommandPaletteMeta`)
- `apps/mvp/src/shell/Palette.tsx` (reference only; the demo's command list is not the source)
- `apps/web/src/shell/entries.ts`, `apps/web/src/shell/platform.ts`, `apps/web/src/stores/palette.ts`, `apps/web/src/stores/theme.ts`

## Requirement

`shell/Palette.tsx` renders the library `CommandDialog` driven by the palette store: open when `store.open` is true and `mode` is `"commands"`. A global key listener in the shell (one `keydown` handler installed once, `shell/shortcuts.ts`) opens it on the platform modifier plus K (`isModPressed(event) && key === "k"`), preventing the browser default; the topbar field already sets the flag. The input placeholder reads "Ask or search". The "Commands" group lists one command per entry of the entries table, in table order, labelled as `Ask-Bar.dc.html` draws them (the entry label if the artboard draws no verb), each showing the entry's icon; then "Toggle theme" and "Keyboard shortcuts". Typing filters the commands with cmdk's matching. Enter on a command runs it and closes the palette: an entry command navigates to `href(id)`; Toggle theme calls the theme store; Keyboard shortcuts sets `mode` to `"shortcuts"` (rendered by ticket 03). Escape closes and returns focus to the element focused before opening (the library dialog handles the focus return; verify). The footer shows the hint "Type / for assistant commands". The "Ask the assistant" row and Items are ticket 02; `CommandEmpty` is not rendered because the Ask row will always be present (leave the list without an empty state in this ticket).

## Acceptance

1. Given the page with focus on the body, when the person presses Ctrl+K (⌘K on macOS), then a dialog opens with an input placeholder "Ask or search", a "Commands" group with fourteen rows in this order: Home, Analyses, Reports, CDS Hooks, Tasks, Sources, Transforms, Monitoring, View definitions, FHIR SQL queries, FHIR SQL views, Admin, Toggle theme, Keyboard shortcuts; and a footer reading "Type / for assistant commands".
2. Given the open palette, when the person types "sour", then the only entry command visible is Sources; Enter closes the dialog and the URL is `/data/sources` with the "Sources" page head.
3. Given the open palette, when the person types "theme" and presses Enter, then the dialog closes and `html` toggles the `dark` class.
4. Given the open palette, when the person presses Escape, then the dialog closes and `document.activeElement` is the element that had focus before (the Ask field when opened from it).
5. Given the open palette, when the person clicks the Ask field in the topbar, then exactly one dialog is open (no duplicate).
6. Given the palette store, when `openPalette("commands")` and `closePalette()` run in a test, then `open` follows (unit test); the shortcuts handler is unit-tested for Ctrl+K on a non-mac platform and ⌘K on mac, and for ignoring Ctrl+K typed inside an `input` only if the design says so (it does not: Ctrl+K opens everywhere).

## Constraints

- One global key handler for the whole app, in `shell/shortcuts.ts`, installed by the Shell; later features add bindings there, never a second listener.
- Library `CommandDialog` only; no custom overlay; the palette is the only modal-like surface (design brief).
- Command labels and order come from the entries table, never a second list.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Ask row, Items, shortcuts mode, `?` and G sequences (tickets 02 and 03); `/` slash commands (`assistant-connection`); `task:` prefix (Tasks).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check`, `test` and `build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
