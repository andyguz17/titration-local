# Epic 04 · Select and delete

Feature: `conversations-page` · Status: see `state.json`

## Goal

On the page Conversations a person checks one or several conversations and deletes them from a line at the foot of the page that says, before they press, that it cannot be undone. The deleted conversations leave the list and Recent at once. On Tasks, a task made by the Assistant in a conversation that was deleted says so instead of offering to open it.

## Why this is one testable unit

Everything is seen in the browser on the running application: the checkboxes, the line at the foot with its count and sentence, the rows that disappear after Delete, Recent, and the origin of a task on the Tasks page.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py conversations-page up
```

Open: http://localhost:5574/conversations. Ready when: the page shows the title "Conversations" and at least three rows, each with a checkbox.

## Scenarios

### S1 · One conversation

- Given: the page Conversations, nothing checked, no line at the foot
- When: the person checks one row
- Then: a line shows at the foot of the page: "1 selected", "Deleted conversations cannot be brought back. What they saved stays in the Library.", and at the right Cancel and Delete. It stays in view while the list scrolls. The row has no menu and the head of the list has no checkbox

### S2 · Cancel, and the filters

- Given: two rows checked, the line reads "2 selected"
- When: the person presses Cancel; then checks a row again and types in the search box
- Then: after Cancel nothing is checked and the line is gone; after typing in the search box nothing is checked and the line is gone again

### S3 · Delete

- Given: two rows checked
- When: the person presses Delete
- Then: the two rows leave the list without a reload, the count on All is two lower, the line is gone, and Recent no longer shows either name. After a reload they are still gone

### S4 · A task whose conversation was deleted

- Given: a task made by the Assistant in a conversation (ask the Assistant on the Tasks page "Create a task: call the lab" and accept it); its From reads "From the Assistant" with "Open the Conversation"
- When: the person deletes that conversation on the page Conversations and opens the task again on Tasks
- Then: From reads "From the Assistant", then "Conversation · deleted, it can no longer be opened", with no "Open the Conversation"

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-selection-foot` | S | none | The line at the foot of a page for selected rows, in `@helios/ui`, with the failed variant |
| `02-select-and-delete` | M | `01-assistant-contract/04-delete`, `02-page/02-page-and-route`, `04-select-and-delete/01-selection-foot` | Checkboxes, the line at the foot, Cancel, Delete, the failed delete; the list, Recent and the Assistant dock after a delete |
| `03-task-origin-deleted` | S | `01-assistant-contract/04-delete` | A task says its conversation was deleted and no longer offers to open it |
