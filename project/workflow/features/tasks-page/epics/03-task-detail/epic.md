# Epic 03 · The task and where it comes from

Feature: `tasks-page` · Status: see `state.json`

## Goal

An open task reads as the artboard draws it: who created it and when, Ask the Assistant, Details with For, Due and Status, and Where it comes from. A task that keeps a passage quotes it, names the report with its section and version, and "Open at this passage" opens the report at that section.

## Why this is one testable unit

Someone opens a task in the browser, reads the detail, presses "Open at this passage" and lands on the section of the report. The task with a passage is created through the service, because no page creates one until `tasks-from-report`.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py tasks-page up
```

Open: http://localhost:5374/tasks. Ready when: the page shows the title "Tasks".

## Scenarios

### S1 · Where it comes from

- Given: a draft report exists and a task whose reference quotes a sentence of its section "Three findings" (the validation of ticket 04 says how to create both)
- When: the person opens the task and presses "Open at this passage"
- Then: the detail says "Created by Maya Okafor" with the time, Details has For, Due and Status, "Where it comes from" shows the quote, the report's name and "Report · Three findings · version 1.0.0"; the button opens the report's editor on the section "Three findings"

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-detail-head-and-details` | M | none | "Created by", Ask the Assistant, Details with For, Due, Status and From |
| `02-quoted-passage-part` | M | none | The library part: a quote, the line of its source, an action |
| `03-where-it-comes-from` | M | `01-task-passage/01-reference-passage`, `03-task-detail/02-quoted-passage-part` | The section with a quote, without one, and absent |
| `04-open-at-this-passage` | M | `03-task-detail/03-where-it-comes-from` | A report opens at the section named in the link |
