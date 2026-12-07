# Epic 02 · The list in the conversation-first design

Feature: `tasks-page` · Status: see `state.json`

## Goal

Tasks opens with the head of a list page (the title and one sentence), without the Mine and Team line, and every row reads as the artboard draws it: the task, the person and the date, and its state.

## Why this is one testable unit

Someone opens the Tasks page in the browser and reads the head and the rows; the data is made with New task on the same page.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py tasks-page up
```

Open: http://localhost:5374/tasks. Ready when: the page shows the title "Tasks".

## Scenarios

### S1 · The head and the rows

- Given: one task created with New task with a date, one without
- When: the person opens Tasks
- Then: the head says "Tasks" and "What people were asked to follow up. A task is created where the finding is: in a report, in an analysis or in the conversation."; there is no Mine or Team; the rows read "Maya Okafor · due <date as YYYY-MM-DD>" and "Maya Okafor · no due date" with the tag "Open"; moving one to In progress changes its tag and the counts

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-page-head` | S | none | Title and sentence of the artboard; the Mine and Team line goes |
| `02-task-rows` | M | none | Rows: the task, "person · due date", the state as a tag |
