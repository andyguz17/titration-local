# Epic 03 · Rename in place

Feature: `conversations-page` · Status: see `state.json`

## Goal

On the page Conversations a person changes the name of a conversation where it is read: a double click on the name, or the pencil beside it, turns the name into a field; Enter or leaving the field saves, Esc leaves the name as it was. The new name shows in the list and in Recent at once.

## Why this is one testable unit

Everything is seen in the browser on the running application: the pencil, the field in the place of the name, the name after Enter, after Esc and after a reload, and the same name in Recent.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py conversations-page up
```

Open: http://localhost:5574/conversations. Ready when: the page shows the title "Conversations" and at least one row.

## Scenarios

### S1 · The pencil

- Given: the page Conversations with at least two conversations
- When: the person puts the pointer on a row
- Then: a pencil named "Rename" shows beside the name of that row and of no other row; it goes away when the pointer leaves the row

### S2 · Rename with a double click

- Given: a conversation whose first question shows under its name
- When: the person double clicks the name, types "Pending tests, second look" and presses Enter
- Then: the name becomes a field in the same place with the old name in it and the first question still under it; after Enter the field closes, the row reads "Pending tests, second look", and Recent shows "Pending tests, second look" for that conversation without a reload. The date in Last message does not change

### S3 · Esc and an empty name

- Given: the field open on a name
- When: the person deletes all the text and presses Enter, then presses Esc
- Then: after Enter the field stays open and nothing is saved; after Esc the field closes and the row reads the old name

### S4 · Leaving the field saves

- Given: the field open, opened with the pencil
- When: the person types a new name and clicks on the title of the page
- Then: the field closes and the row reads the new name; it still reads it after a reload

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-rename-in-place` | M | `01-assistant-contract/03-rename`, `02-page/02-page-and-route` | The pencil and the field on a row; saving, Esc, the empty name, the failed rename; the new name in the list and in Recent |
