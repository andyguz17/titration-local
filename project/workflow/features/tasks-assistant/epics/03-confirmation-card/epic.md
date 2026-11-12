# Epic 03 · The confirmation card creates and changes tasks

Feature: `tasks-assistant` · Status: see `state.json`

## Goal

Meeting notes become one confirmation card with the tasks the Assistant wants to create; the person accepts, rejects or asks for changes, and only Accept creates them. A created task says "From the Assistant" and opens its Conversation. A change of substance to existing tasks is confirmed the same way; a wording fix is applied directly.

## Why this is one testable unit

Seen in the Conversation (the card, its rows and its button) and on the Tasks page (the tasks that exist before and after).

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py tasks-assistant up
```

Open: `http://localhost:5374/tasks`. Ready when: the Tasks page shows and `curl -s http://localhost:3200/health` contains `"mcp":"available"`.

`TS` is `bash /home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/tasks.sh`.

## Scenarios

### S1 · Meeting notes become one card

- Given: the Tasks page with the Assistant open
- When: paste "Make tasks from these notes: MAN03 call the lab about the cultures. MAN03 book the room for Thursday. MAN03 send the minutes. MAN03 review figure 3 by tomorrow." and send
- Then: one card titled with "4 tasks", four rows each with its line and "for Maya Okafor" (the fourth also "by" a day), and the button "Accept 4 tasks"; the Tasks page lists none of them

### S2 · Ask for a change, then accept

- Given: S1
- When: type "Drop the minutes one", wait, then choose "Accept 3 tasks"
- Then: the card now has three rows; after Accept each row gets its check, the Assistant says the tasks were created, and the Tasks page lists the three

### S3 · From the Assistant

- Given: S2
- When: open one of the three tasks
- Then: From says "From the Assistant" with a link that opens the Conversation of S1; Activity starts with created by Maya Okafor

### S4 · Reject

- Given: the Assistant open
- When: ask "Create a task: MAN03 rejected one" and choose Reject
- Then: the card closes and no task with that line exists

### S5 · A wording fix and a change of substance

- Given: the three tasks of S2
- When: ask "Fix the typo in the task MAN03 call the lab about the cultures: it should say culture results"; then ask "Move all my open MAN03 tasks to next Monday"
- Then: the first is applied with no card and the line changes; the second shows a card with one row per task and the change under each line, and the dates change only after Accept

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-confirmation-presentation` | L | `01-read-and-note/04-agent-instructions` | `confirm_plan` carries a presentation and row details; the instructions for creating and changing tasks |
| `02-generic-card` | M | `01-confirmation-presentation` | The confirmation card draws icon, title, rows and Accept label from the presentation |
| `03-web-from-assistant` | S | `01-read-and-note/02-assistant-origin` | "From the Assistant" in the row and the task, opening the Conversation |
