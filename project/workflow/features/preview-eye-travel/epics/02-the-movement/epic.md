# Epic 02 · The movement

Feature: `preview-eye-travel` · Status: see `state.json`

## Goal

A preview travels from the conversation to its place with Add to analysis and with the eye, and on adding its border folds into the rule of what is new.

## Why this is one testable unit

Three presses in the product show it whole: add, the eye, and add after the eye.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py preview-eye-travel up
```

Open: http://localhost:5274. Ready when: the Start page shows the composer. The Assistant needs its key (`.claude/workflow/README.md`).

## Scenarios

### S1 · The eye, then add

- Given: a preview in a conversation (start a conversation, send "How are we doing on tests pending at discharge?", wait until the page is drawn on the right, then send "Is the share of pending tests going up? Just tell me here."; the answer carries a box that says "not in the analysis yet" (if not, send "Show me that as a chart I could add later."))
- When: you press its eye, wait, and press Add to analysis in the frame
- Then: the preview travels to the end of the page and stays as "Preview · not in the analysis yet"; on adding, the figure does not move, the border folds to the left and is the rule, and "New in version 2" appears

### S2 · Add directly

- Given: another preview
- When: you press Add to analysis in the conversation, without the eye
- Then: it travels the same way and the border folds into the rule at the end

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-add-travel` | M | `01-colours-of-what-is-new/01-preview-frame` | The travel of Add to analysis with the new border and space |
| `02-eye-travel` | L | `02-the-movement/01-add-travel` | The eye travels and lands as a preview |
| `03-border-folds` | L | `01-colours-of-what-is-new/02-mark-rule`, `02-the-movement/02-eye-travel` | The border folds into the rule on adding |
