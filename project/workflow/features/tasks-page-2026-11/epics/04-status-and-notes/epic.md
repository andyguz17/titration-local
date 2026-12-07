# Epic 04 · Status and notes

Feature: `tasks-page` · Status: see `state.json`

## Goal

A person moves a task to In progress and to Done from the task itself, sees the green band with who and when, reopens it, and adds notes; every change is a line in Activity and the list, the counts and the summary follow at once.

## Why this is one testable unit

One task on the Tasks page, a few clicks, and what the page shows after each; a reload proves it was stored.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py tasks-page up
```

Open: `http://localhost:5374/tasks`. Ready when: the head says "Tasks".

## Scenarios

### S1 · In progress, then Done

- Given: a task "MAN04 call the lab" created with New task
- When: the person chooses In progress in the task, then Done
- Then: after In progress the row leaves Open and the filter says In progress 1; after Done the green band says "Done by Maya Okafor" with the time and Reopen, the row is under Done, the to-do count dropped by one, and Activity lists "started on it" then "marked it done"

### S2 · Reopen

- Given: S1
- When: the person chooses Reopen
- Then: the band disappears at once, the status is Open, the row is back under Open, and Activity ends with "Maya Okafor reopened this"

### S3 · A note that stays

- Given: S2
- When: the person types "MAN04 the lab answers Thursday" in "Add a note", chooses Add, and reloads the page
- Then: Activity ends with "Maya Okafor added a note: “MAN04 the lab answers Thursday”" before and after the reload; the field is empty again

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-status-band-notes` | M | `02-tasks-page/04-task-detail` | The status control, the Done band with Reopen, and notes, wired to the service |
