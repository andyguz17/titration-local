# Epic 02 · The page Conversations

Feature: `conversations-page` · Status: see `state.json`

## Goal

See all beside Recent opens the page Conversations at `/conversations`. It lists every conversation of the Organization with its name, its first question and the date of its last message, newest first. The person searches by name or by what was asked, filters by the date of the last message, and sees the page as drawn when nothing matches, when there are no conversations, while it loads, when the list cannot be read and when the Assistant is not available.

## Why this is one testable unit

Everything is seen in the browser on the running application: the person presses See all, reads the page, types in the search and picks a date. The states that need a stopped or slow service are covered by named tests.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py conversations-page up
```

Open: http://localhost:5574/conversations. Ready when: the page shows the title "Conversations".

## Scenarios

### S1 · See all opens the page

- Given: the application open on http://localhost:5574/tasks and at least one conversation
- When: the person presses See all beside Recent
- Then: the address becomes http://localhost:5574/conversations; the page shows the title "Conversations", the sentence "Every conversation you have had with the Assistant.", New conversation dimmed, All with a number, Saved something and Nothing saved dimmed without numbers, the search "Search by name or by what was asked", the date control "Any time", and a table with the columns Conversation, What it saved, Last message. No entry of the menu is marked

### S2 · What a row says

- Given: a conversation whose last message was sent today
- When: the person reads its row
- Then: the name as plain text with the first question under it, nothing under What it saved, and "Today" followed by the hour and minute of the last message under Last message. Pressing the name opens nothing. The list is ordered newest first

### S3 · Every conversation, in stretches

- Given: more than 50 conversations
- When: the person scrolls the list to its end
- Then: the next conversations appear while scrolling, down to the oldest one; the number on All is the number of all conversations from the start; no text says "first 50" or similar

### S4 · Search and date

- Given: the page with conversations
- When: the person types part of a name or of a first question, then opens the date control and chooses Today
- Then: only the conversations that match stay, the number on All is the number of matches, the control reads "Today" and Today is checked in the menu (Any time, Today, Last 7 days, Last 30 days, Older than 30 days)

### S5 · Nothing matches

- Given: the page with conversations
- When: the person types a text no conversation has
- Then: the page says "No conversation matches this search or date" with the button Clear search and date; All shows 0; pressing the button empties the search, sets the date to "Any time" and shows the list again

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-web-client` | M | `01-assistant-contract/02-list` | The web's contract and client follow the new list; Recent and the old dock keep working |
| `02-page-and-route` | M | `02-page/01-web-client` | `/conversations`, See all enabled, the head, the filters in place and the table loaded in stretches of 50 |
| `03-search-and-date` | M | `02-page/02-page-and-route` | The search, the date menu, the count that follows the result, and the no-result state |
| `04-states` | S | `02-page/02-page-and-route` | No conversations, loading, the list cannot be read, the Assistant not available |
