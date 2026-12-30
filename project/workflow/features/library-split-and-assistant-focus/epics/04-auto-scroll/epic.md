# Epic 04 · Answers read from the start; the panel shows the part

Feature: `library-split-and-assistant-focus` · Status: see `state.json`

## Goal

After sending, the question moves to the top and the answer is read from its first line; reopening a conversation shows its end; the analysis panel goes to the part the Assistant adds, changes or points to; a hand scroll always wins.

## Why this is one testable unit

A person watches it in the browser while the Assistant answers and changes an analysis.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py library-split-and-assistant-focus up
```

Open: http://localhost:5274. Ready when: the page shows the menu and the composer. Data: load the sample through HIE so HFS has patients (orchestrator step).

## Scenarios

### S1 · Question to the top

- Given: a conversation with a long earlier answer
- When: the person sends a question
- Then: the question goes to the top of the column and the answer grows under it; when it ends nothing moves

### S2 · Reopen

- Given: a conversation from earlier
- When: the person opens it from Conversations
- Then: it shows its end, as today

### S3 · Panel to the part

- Given: an analysis open with several parts
- When: the person asks to change the last table
- Then: the panel moves to that table

### S4 · Pointing

- Given: the same analysis
- When: the person asks about a figure lower on the page
- Then: the panel brings that figure into view

### S5 · Hand scroll wins

- Given: an answer in progress
- When: the person scrolls
- Then: nothing moves the view any more during that turn

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-conversation-scroll` | M | none | Question-to-top as the only conversation scroll |
| `02-panel-goes-to-the-part` | M | none | The analysis panel goes to the part the Assistant changed |
| `03-assistant-shows-a-part` | M | `04-auto-scroll/02-panel-goes-to-the-part` | The Assistant can bring a part into view |
