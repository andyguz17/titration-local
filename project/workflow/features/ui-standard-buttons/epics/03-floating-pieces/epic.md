# Epic 03 · What floats

Feature: `ui-standard-buttons` · Status: see `state.json`

## Goal

Every piece that floats over the page (a menu, the bar over a selection, the floating composer of a comment or a task, a tooltip, a dialog) is flat: a 1 px hairline border, 4 px corners, no shadow.

## Why this is one testable unit

A person opens a menu or rests the pointer on an icon button and sees a flat piece with a thin border; nothing looks lifted off the page.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py ui-standard-buttons up
```

Open: http://localhost:6074 (Storybook: http://localhost:6906). Ready when: Start shows the composer.

## Scenarios

### S1 · A menu

- Given: the web open
- When: the person clicks the avatar, then opens the version control of an analysis
- Then: each menu is flat, with a hairline border and 4 px corners; none casts a shadow

### S2 · A tooltip

- Given: an analysis open on the right
- When: the person rests the pointer on Close
- Then: the tooltip is flat, with a hairline border and 4 px corners

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-flat-floating-pieces` | M | `01-standard-button/01-corner-and-shadow-tokens` | Menus, popups, the selection bar, the floating composer, tooltips and dialogs lose the shadow and get a hairline |
