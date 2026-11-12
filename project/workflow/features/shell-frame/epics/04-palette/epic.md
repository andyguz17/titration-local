# Epic 04 · Palette

Feature: `shell-frame` · Status: see `state.json`

## Goal

Ctrl+K (⌘K on macOS), or the topbar field, opens the palette over a dimmed page: typing filters the commands (one per menu entry, Toggle theme, Keyboard shortcuts), Items appear once other modules register them, and the last row always reads "Ask the assistant: <what was typed>" so free text never dead-ends. Enter acts and closes; Escape closes and returns focus. `?` outside an input, or the user menu, opens the same palette in shortcuts mode listing every shortcut with key caps for the platform. G then H, G then A, G then R go to Home, Analyses, Reports.

## Why this is one testable unit

A person presses keys and watches the palette, the URL and the page head. Every step is visible or in the URL.

## Start

```sh
pnpm --filter @helios/ui build
pnpm --filter @titration/web dev
```

Open: http://localhost:5174. Ready when: the Shell with the topbar is visible.

## Scenarios

### S1 · Palette navigates

- Given: the person is on Home
- When: they press Ctrl+K (⌘K on macOS), type "sour" and press Enter
- Then: the palette closes and the centre shows the "Sources" page head; the URL is `/data/sources`

### S2 · Commands without text

- Given: the palette is open with no text
- When: the person reads it
- Then: a "Commands" group lists the twelve entries plus "Toggle theme" and "Keyboard shortcuts"; there is no "Items" group; the last row reads "Ask the assistant: …"; a footer hint reads "Type / for assistant commands"

### S3 · Ask row echoes and hands over

- Given: the palette is open
- When: the person types "which analyses ran today"
- Then: no command matches, the last row reads "Ask the assistant: which analyses ran today"; pressing Enter closes the palette and the text is stored as the last handover (nothing else is visible, the Assistant is not built yet)

### S4 · Shortcuts mode

- Given: the person is on any page, focus not in an input
- When: they press `?`
- Then: the palette opens in shortcuts mode with three groups, Everywhere, In the assistant, In an analysis, and the fourteen shortcuts with key caps showing "Ctrl" on Windows and Linux ("⌘" on macOS); pressing Escape closes it and focus returns to where it was

### S5 · Shortcuts from the menu and the G sequences

- Given: the user menu is open
- When: the person activates "Keyboard shortcuts"
- Then: the palette opens in shortcuts mode. Then, with the palette closed and focus outside inputs, pressing G then A shows Analyses, G then R shows Reports, G then H shows Home

### S6 · Toggle theme from the palette

- Given: the theme is light and the palette is open
- When: the person types "theme" and presses Enter
- Then: the palette closes and the frame is dark

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-palette-dialog-and-commands` | M | `03-topbar-and-menu/02-user-menu` | `CommandDialog` bound to the palette store and Ctrl/⌘K; Commands from the entries table plus Toggle theme and Keyboard shortcuts; filter, Enter, Escape, focus return, footer hint |
| `02-ask-row-and-items` | S | `01-palette-dialog-and-commands` | Always-last Ask row echoing the text; Enter stores the handover; Items group from the store's registry, hidden while empty |
| `03-shortcuts-mode-and-sequences` | M | `02-ask-row-and-items` | Shortcuts mode with the three drawn groups and platform key caps; `?` and G H / G A / G R outside inputs |
