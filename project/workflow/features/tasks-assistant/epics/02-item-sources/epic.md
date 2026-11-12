# Epic 02 · Sources that open the task

Feature: `tasks-assistant` · Status: see `state.json`

## Goal

An answer that used tasks ends with those tasks as sources; choosing one opens the task. Answers of Analysis keep their run source as before.

## Why this is one testable unit

Seen under an answer in the Conversation and by one click that lands on the task.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py tasks-assistant up
```

Open: `http://localhost:5374/tasks`. Ready when: the Tasks page shows and `curl -s http://localhost:3200/health` contains `"mcp":"available"`.

`TS` is `bash /home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/tasks.sh`.

## Scenarios

### S1 · The tasks used

- Given: two tasks created by hand, "MAN02 call the lab" due tomorrow and "MAN02 book the room"
- When: ask the Assistant "List my open tasks"
- Then: under the answer the sources line names "MAN02 call the lab" and "MAN02 book the room"

### S2 · One click

- Given: S1
- When: choose "MAN02 call the lab" in the sources line
- Then: the Tasks page shows that task open

### S3 · Analysis as before

- Given: an analysis with a finished run
- When: ask the Assistant a question it answers from that run
- Then: the sources line names the run as it did before this feature

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-assistant-item-sources` | M | `01-read-and-note/03-mcp-task-tools` | Item sources in the assistant service, filled by the task tools |
| `02-web-source-links` | S | `01-assistant-item-sources` | The sources line shows item sources as links |
