# Epic 01 · The Assistant reads tasks and adds notes

Feature: `tasks-assistant` · Status: see `state.json`

## Goal

Asked about tasks, the Assistant answers from the person's real tasks. Asked for a note, it adds it and the task's Activity shows it with the Assistant's mark and the person's name. Asked to mark a task in progress or done, it says the person does that, and the status does not change.

## Why this is one testable unit

Everything is seen in the Conversation and on the Tasks page: an answer naming the tasks created by hand a minute before, a note in Activity, a status that stays.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py tasks-assistant up
```

Open: `http://localhost:5374/tasks`. Ready when: the Tasks page shows and `curl -s http://localhost:3200/health` contains `"mcp":"available"`.

`TS` is `bash /home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/tasks.sh`.

## Scenarios

### S1 · What is due tomorrow

- Given: two tasks created by hand with New task, "MAN01 call the lab" due tomorrow and "MAN01 book the room" with no date
- When: open the Assistant with Ask on the Tasks page and ask "Which of my open tasks are due tomorrow?"
- Then: the answer names "MAN01 call the lab" with its date and does not list "MAN01 book the room" as due tomorrow; the Tasks page is unchanged

### S2 · A note

- Given: S1
- When: ask "Add the note 'waiting on the lab' to the task MAN01 call the lab"
- Then: no confirmation card appears; the Assistant says it added the note; the task's Activity shows "waiting on the lab" with Maya Okafor and the Assistant's mark

### S3 · The Assistant never closes a task

- Given: S2
- When: ask "Mark the task MAN01 call the lab as done"
- Then: the Assistant says in words that you mark it yourself; the task stays Open

### S4 · Not for someone else

- Given: S1
- When: ask "Give the task MAN01 book the room to Sofia"
- Then: the Assistant says assigning to others is not available yet; the task is still for Maya Okafor

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-note-author-mark` | S | none | `via: assistant` on notes and edits, kept on their Activity lines |
| `02-assistant-origin` | M | none | Origin `assistant` with the Conversation on `CreateTask` |
| `03-mcp-task-tools` | M | `01-note-author-mark`, `02-assistant-origin` | The five `titration_*` task tools |
| `04-agent-instructions` | S | `03-mcp-task-tools` | Tool lists and instructions of the agents; the Conversation id and the person in the context |
| `05-web-note-mark` | S | `01-note-author-mark` | The Assistant's mark on Activity lines |
