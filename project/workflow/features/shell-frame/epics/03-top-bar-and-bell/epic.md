# Epic 03 · The top bar and the bell

Feature: `shell-frame` · Status: see `state.json`

## Goal

The top bar follows the artboard: no Ask field, and at the right the bell, the theme toggle and the avatar. The bell tells how many tasks are open and takes the person to Tasks.

## Why this is one testable unit

It is seen in the browser: the person creates tasks on the Tasks page and watches the bell.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py shell-frame up
```

Open: http://localhost:5274. Ready when: the top bar shows the bell.

## Scenarios

### S1 · The top bar

- Given: the application open on any page
- When: the person looks at the top bar
- Then: there is no Ask field; at the right, in this order: the bell, the theme toggle, the avatar

### S2 · Nothing waiting

- Given: no open task (finish any open one on the Tasks page)
- When: the person reloads and looks at the bell
- Then: the bell shows no number

### S3 · The bell counts and opens Tasks

- Given: two open tasks, created from Tasks › New task
- When: the person reloads, looks at the bell and presses it
- Then: the bell shows 2; pressing it opens Tasks

### S4 · Dark

- Given: the application
- When: the person presses the theme toggle
- Then: the menu and the top bar turn dark and keep their layout

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-top-bar` | S | `01-ui-frame-parts/01-topbar-title` | The top bar without the Ask field, with the title area |
| `02-bell-to-tasks` | S | `01-ui-frame-parts/02-bell`, `03-top-bar-and-bell/01-top-bar` | The bell reads the open tasks and opens Tasks |
