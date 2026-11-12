# Epic 05 · "task: …" in the Ask bar

Feature: `tasks-page` · Status: see `state.json`

## Goal

From any page, a person opens the Ask bar, types "task: …" and gets a "Create a task" row that names what is open. Enter creates the task for them, about that thing, and opens it in Tasks; Tab opens the New task form filled in to change it first.

## Why this is one testable unit

The Ask bar is reachable from every page with one key; the result is a task on the Tasks page.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py tasks-page up
```

Open: `http://localhost:5374/reports`. Ready when: the head says "Reports".

## Scenarios

### S1 · Enter creates it

- Given: the person is on Reports
- When: they press Ctrl K (⌘K on macOS), type "task: MAN05 check the Q3 number"
- Then: a group "Create a task" shows the row "MAN05 check the Q3 number" with "about Reports, the page that is open"; a second row "Open it in Tasks first, to change it" with Tab; "Do it with the assistant" is greyed out
- When: they press Enter
- Then: Tasks opens on the new task: From "From the Ask bar · Reports", About "Reports" with Open, For Maya Okafor

### S2 · Tab edits first

- Given: the person is on an analysis
- When: they open the Ask bar, type "task: MAN05 review the chart" and press Tab
- Then: the New task form opens with the line filled in and About closed on that analysis; Create makes the task, Cancel makes nothing

### S3 · The Ask bar is otherwise the same

- Given: any page
- When: they open the Ask bar and type "ana"
- Then: the commands and items it showed before this feature are there, and no "Create a task" group

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-palette-query-rows` | M | none | The palette accepts rows that depend on what is typed, contributed by a module |
| `02-create-task-row` | S | `01-palette-query-rows`, `03-create-and-edit/01-new-task-form` | The "Create a task" row: Enter creates and opens, Tab opens the form filled |
