# Epic 02 · Ask from Home

Feature: `home-assistant-actions` · Status: see `state.json`

## Goal

Home has its Ask buttons. Ask in the page head opens the Conversation about Home; the Ask icon on a Needs you row opens it about that row, with three starters. With the panel open, Home falls to one column so the rows keep their width.

## Why this is one testable unit

Everything is seen on the Home page with the mouse: two buttons, the token in the composer, the starters, the layout beside the panel.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py home-assistant-actions up
```

Open: http://localhost:5574. Ready when: Home shows the greeting and the data line.

## Scenarios

### S1 · Ask from the head

- Given: Home, the Assistant connected
- When: the person chooses Ask in the page head
- Then: the panel opens; the composer shows the token "Home"; the title reads "Ask about this page", the note "Answers stay here. Changes wait for your approval in this Conversation.", and the starters are "What needs me?", "Is the data fresh?", "Explain what this page shows"

### S2 · Ask from a row

- Given: a "Run failed" row in Needs you
- When: the person hovers the row and chooses its Ask icon
- Then: the composer shows the row's title as the token; the title reads "Ask about this row"; the starters are "What is this?", "Why does it need me?", "What can I do about it?"

### S3 · The row is understood

- Given: S2
- When: the person sends "Why?"
- Then: the answer names the analysis of that run and its failure, without the person naming either

### S4 · One column beside the panel

- Given: a 1440 px wide window, Home with the panel closed (Needs you on the left, the margin on the right)
- When: the panel opens
- Then: "Pick up where you left off" and "Coming up" sit under Needs you; no button of a row overlaps another text

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-attention-row-context` | M | none | The Assistant accepts a Home row as context, with its starters |
| `02-home-ask-buttons` | M | `02-ask-from-home/01-attention-row-context` | Head Ask and row Ask on the page |
| `03-home-single-column-beside-dock` | S | none | The margin stacks when the layout is narrow |
| `04-changes-note-copy` | S | none | The note under the starters title |
