# Epic 02 · The Tasks page

Feature: `tasks-page` · Status: see `state.json`

## Goal

Work › Tasks shows the person's tasks from the service: the empty state, the list with the search above it and the Open · In progress · Done filter, the task with its facts, what it is about, details and Activity, and the loading and error states. Team and everything about other people is visible and disabled.

## Why this is one testable unit

A person opens one page and sees tasks that were created through the service; no other page is involved.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py tasks-page up
```

Open: `http://localhost:5374/tasks`. Ready when: the head says "Tasks". `TS` is `bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh`.

## Scenarios

### S1 · Nothing yet

- Given: no task is open or in progress (`$TS counts` prints `0 0` first)
- When: the person opens Work › Tasks
- Then: Mine is selected and Team is greyed out; the filter says Open 0; under it "Nothing for you right now"; on the right "Tasks you create show up here." with a New task button; the Tasks entry of the sidebar has no count

### S2 · The list and a task

- Given: `$TS new "MAN02 call the lab" $($TS tomorrow)` and `$TS new "MAN02 book the room"`
- When: the person reloads Tasks and chooses the first row
- Then: the summary says "2 to do for you · 1 due tomorrow"; Open 2; the first row's date is amber and says tomorrow; the task shows the status control, For Maya Okafor, By when, From "Created by hand", About "Not about anything in the app · Point it at something", and Activity with "Maya Okafor created this by hand"

### S3 · Search

- Given: S2
- When: the person types "lab" in the search above the list
- Then: one row stays with "lab" marked, the search says "1 of 2 match"; the × restores both rows

### S4 · The service is down

- Given: S2 with Tasks open in the browser
- When: the stack is stopped with `python3 /home/andres/Helios/titration/.claude/workflow/stack.py tasks-page down` and the person chooses the In progress filter
- Then: the head, Mine | Team and the filter stay; the list says "Could not load tasks." with Retry; after `stack.py tasks-page up`, Retry fills the list without a reload

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-ui-parts` | M | none | The parts the version 5 artboards need and `@helios/ui` lacks |
| `02-web-service-and-store` | S | `01-tasks-service/05-search-references` | `services/tasks` and the `tasks` store over the generated contract |
| `03-list-and-views` | M | `01-ui-parts`, `02-web-service-and-store` | Head, Mine | Team, summary, search, filter, rows, empty state |
| `04-task-detail` | M | `03-list-and-views` | The task: head, facts, About, Details, Activity |
| `05-loading-and-error` | S | `04-task-detail` | Skeletons, the inline notice with Retry, a task that does not exist |
