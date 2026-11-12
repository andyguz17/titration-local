# Epic 03 · Creating and editing a task

Feature: `tasks-page` · Status: see `state.json`

## Goal

A person creates a task by hand with one required field, picks what it is about with a typeahead, corrects a task with the same form, and points a task about nothing at something without leaving it.

## Why this is one testable unit

Everything happens on the Tasks page with the keyboard and the pointer; the result is a row in the list and lines in Activity.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py tasks-page up
```

Open: `http://localhost:5374/tasks`. Ready when: the head says "Tasks".

## Scenarios

### S1 · New task with nothing in particular

- Given: the person is on Reports and then opens Work › Tasks
- When: they choose New task, type "MAN03 confirm the room" and choose Create
- Then: the form showed For as "Maya Okafor", not editable, and About as a closed field "Nothing in particular"; after Create the task is open, in the Open list, From "Created by hand", About "Not about anything in the app · Point it at something"

### S2 · The one required field

- Given: the New task form
- When: they choose Create with the line empty
- Then: the field is marked and says "Write what to do."; nothing is created

### S3 · About is a typeahead

- Given: an analysis exists; the New task form, opened after visiting Reports
- When: they focus About, then type part of the analysis's name
- Then: focused and empty it suggests "The page you came from" with Reports and the hint "Type to search analyses, transforms, sources and pages"; while typing, only matches show, grouped by kind with the typed part marked; choosing one closes the field on that thing with an ×

### S4 · Edit

- Given: the task of S1
- When: they choose Edit, change the line and the date, and choose Save
- Then: the task shows the new line and date, and Activity gained "changed the line" and "changed the date"

### S5 · Point it at something

- Given: the task of S1
- When: they choose "Point it at something", type part of the analysis's name and choose it
- Then: About shows the analysis with Open, the rest of the task did not move, and Activity gained "pointed it at <name>"

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-new-task-form` | M | `02-tasks-page/04-task-detail` | `/tasks/new`: the form, the required line, About as a typeahead, Create |
| `02-edit-and-point-at` | M | `01-new-task-form` | Edit with the same form; Point it at something in place |
