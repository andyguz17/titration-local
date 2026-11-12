# Epic 02 · The control and the shortcut in the app

Feature: `shell-sidebar-collapse` · Status: see `state.json`

## Goal

A person collapses the left menu to its icons and expands it again with one visible control at the menu's foot or with Ctrl/⌘ B. The choice survives navigation and reload, and nothing else ever changes the menu's width: no page forces it and the edge of the menu is no longer a control.

## Why this is one testable unit

Everything is observed in the browser on any page of the app: the control, the two widths, the tooltips, the shortcut and the shortcuts list.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py shell-sidebar-collapse up
```

Open: http://localhost:5274. Ready when: the Home page shows the menu with the four groups.

## Scenarios

### S1 · Collapse, reload, expand

- Given: the app is open on Home with the menu expanded.
- When: the person clicks "Collapse menu" at the foot of the menu, reloads the page, hovers the Reports icon, then presses Ctrl/⌘ B.
- Then: after the click the menu is a narrow column of icons with only the orb on top; after the reload it is still collapsed; the Reports icon shows the tooltip "Reports"; after the shortcut the menu is expanded again with "Collapse menu" at its foot. Pressing `?` lists "Collapse or expand the menu".

### S2 · Nothing else moves it

- Given: the menu is expanded.
- When: the person opens Sources and starts New source, then types in any text field and presses Ctrl/⌘ B there.
- Then: the menu stays expanded in both cases, and clicking the menu's right edge does nothing.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-ui-foot-control` | M | `01-design/01-brief-and-artboards` | `SidebarCollapseButton` in `@helios/ui`, with stories, tests and the reference screens |
| `02-web-control-and-shortcut` | M | `02-control-and-shortcut/01-ui-foot-control` | The app renders the control, binds Ctrl/⌘ B, lists it, removes the edge strip and the forced rail; ROADMAP line |
