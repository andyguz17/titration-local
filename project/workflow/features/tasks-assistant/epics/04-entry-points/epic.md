# Epic 04 · The entries to the Assistant

Feature: `tasks-assistant` · Status: see `state.json`

## Goal

From the Tasks page, Ask to add opens the Conversation ready for a request; "Do it with the assistant" on a task opens it with the task as context; from the Ask bar, ⌘Enter on a "task: …" line asks the Assistant for that task about the open page. With the Assistant unavailable the three are disabled with the usual notice.

## Why this is one testable unit

Three controls a person presses and what the Conversation shows next.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py tasks-assistant up
```

Open: `http://localhost:5374/tasks`. Ready when: the Tasks page shows and `curl -s http://localhost:3200/health` contains `"mcp":"available"`.

`TS` is `bash /home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/tasks.sh`.

## Scenarios

### S1 · Ask to add

- Given: the Tasks page
- When: choose Ask to add under the list
- Then: the Assistant opens with the cursor in the composer; pasting notes and sending gives the card of epic 03

### S2 · Do it with the assistant

- Given: a task "MAN04 tighten the safety paragraph" pointing at Reports, with details
- When: open it and choose "Do it with the assistant"; then ask "What is this task about?"
- Then: the Conversation opens with a context chip showing the task's line; the answer names the line and Reports

### S3 · No tool yet

- Given: S2
- When: ask "Do it"
- Then: the Assistant says it has no tool to change that yet, changes nothing, and the task stays Open. (When the thing is an analysis, it works with the Analysis tools instead.)

### S4 · ⌘Enter from the Ask bar

- Given: the Analyses page
- When: press ⌘K (Ctrl+K), type "task: MAN04 review the list" and press ⌘Enter (Ctrl+Enter)
- Then: the Ask bar closes, the Conversation opens with that request sent, and the card offers "Accept 1 task"; after Accept the task exists and points at the page

### S5 · Unavailable

- Given: the stack started without the Assistant, or the assistant service stopped
- When: open the Tasks page and a task
- Then: Ask to add and "Do it with the assistant" are disabled with the notice that the Assistant is unavailable; the Ask bar's row is disabled

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-ask-to-add` | S | none | Ask to add opens the Conversation on the Tasks page |
| `02-do-it-with-the-assistant` | M | `01-read-and-note/04-agent-instructions` | The task as context, the chip, the action in the task head |
| `03-ask-bar-mod-enter` | S | `03-confirmation-card/02-generic-card` | ⌘Enter on the Ask bar's task row |
| `04-docs` | S | none | Tasks brief decision log, feature brief, roadmap |
