# Epic 05 · The analysis beside the conversation

Feature: `analysis-artifact` · Status: see `state.json`

## Goal

The conversation page shows an analysis on its right: the header that says what it is and where it came from, the date of its data, and its page, which fills in as its calculations answer. The conversation points at it with a row; Close gives the conversation the whole width and the row brings the analysis back, today or next week. A page that cannot be shown says so, and deleting the conversation takes its analyses with it.

## Why this is one testable unit

A person does it in the browser, on the conversation page, from a question to the analysis on the right.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-artifact up
```

Open: http://localhost:5474. Ready when: the Start page shows the composer.

## Scenarios

### S1 · It is made while the person watches (S1, S2, S5 of the feature)

- Given: a new conversation
- When: the person asks "How many patients do we have, by gender? Show it as an analysis."
- Then: the analysis opens on the right saying "Being made" and its parts appear as they are ready; when the Assistant finishes, the conversation has two sentences and a row with the analysis' name, and the header reads "Analysis · draft, not saved yet · made by the Assistant, no playbook" with the data date under it; Save to Library and More are disabled

### S2 · Close and come back

- Given: that analysis open
- When: the person presses Close, goes to another conversation, comes back and clicks the row
- Then: Close gives the conversation the full width; the row opens the same analysis with its numbers

### S3 · Deleting the conversation

- Given: that conversation
- When: the person deletes it in Conversations
- Then: the conversation is gone and the address of its analysis says "This analysis does not exist."

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-panel-open-close` | M | `01-page-frame/04-product-parts`, `04-assistant-authoring/02-authoring-skill` | The panel, its header, the row, Close and coming back |
| `02-live-fill` | M | `01-panel-open-close`, `01-page-frame/01-artifact-frame`, `01-page-frame/02-page-kit`, `03-calculation-runs/01-run-calculations` | The page in the frame, filled as calculations answer |
| `03-render-check` | M | `02-live-fill` | The Assistant checks its page; the fallback when a page cannot be shown |
| `04-delete-with-conversation` | S | `01-panel-open-close` | Deleting a conversation deletes its analyses |
