# Epic 06 · Home is the inbox, the sidebar counts

Feature: `tasks-page` · Status: see `state.json`

## Goal

Home shows the person's real tasks: a "Task for you" row per task to do in Needs you, "N tasks for you" in Pick up where you left off, and the tasks due in Coming up, one entry per day. The Tasks entry of the sidebar carries the number of tasks to do, on every page.

## Why this is one testable unit

A person creates a task, opens Home and reads three sections and the sidebar; marking the task done empties them again.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py tasks-page up
```

Open: `http://localhost:5374/`. Ready when: Home greets the person. `TS` is `bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh`.

## Scenarios

### S1 · No tasks, nothing about tasks

- Given: nothing is to do (`$TS counts` begins `0 0`)
- When: the person opens Home
- Then: no "Task for you" row, no "tasks for you" line, no "task due" entry, and the Tasks entry of the sidebar has no number

### S2 · Tasks show up

- Given: `$TS new "MAN06 call the lab" $($TS tomorrow)` and `$TS new "MAN06 book the room"`
- When: the person reloads Home
- Then: Needs you has two "Task for you" rows with the line, what it is about and the date, the first one's date amber and saying tomorrow, each with one Open button and no mention of who asked; Pick up where you left off begins with "2 tasks for you" and "1 due tomorrow"; Coming up has "1 task due: MAN06 call the lab" under tomorrow's date; the sidebar's Tasks entry shows 2

### S3 · Open lands on the task

- Given: S2
- When: the person chooses Open on the first row
- Then: Tasks opens on "MAN06 call the lab"

### S4 · Done clears it

- Given: S3
- When: the person chooses Done and goes back to Home
- Then: one "Task for you" row is left, "1 task for you", no "task due" entry, and the sidebar shows 1, without reloading the page

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-home-reads-tasks` | M | `01-tasks-service/02-list-tasks`, `02-tasks-page/02-web-service-and-store` | Home's three sections read tasks; the sidebar count; the roadmap line |
