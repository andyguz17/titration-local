# Epic 01 · The content of a step reads as code

Feature: `study-step-json` · Status: see `state.json`

## Goal

A person who picks a step in Study reads what it sent and what came back as formatted, coloured JSON that they can fold and copy, and reads plain text as text.

## Why this is one testable unit

Anyone can check it by opening one question in Study and picking its steps.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py study-step-json up
sh /home/andres/Helios/titration/.claude/workflow/features/study-step-json/epics/01-step-content-as-code/tickets/02-step-boxes-in-the-editor/seed.sh
```

Open: http://localhost:5374/study/step-json-check/q1. Ready when: the page shows six steps.

## Scenarios

### S1 · A tool that answered with data

- Given: the page of the question
- When: step 2 is picked
- Then: both boxes show indented JSON with field names, texts and numbers in different colours; Fold on a line hides that part and Copy copies the whole content

### S2 · A step that failed

- Given: the same page
- When: step 3 is picked
- Then: "What came back" shows the error as a plain sentence, with no colours

### S3 · A very long result

- Given: the same page
- When: step 5 is picked
- Then: it opens without a visible pause and scrolls inside its box

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-editor-wraps-long-lines` | S | none | The code editor can wrap long lines |
| `02-step-boxes-in-the-editor` | M | `01-editor-wraps-long-lines` | The two boxes of a step use the editor, read-only |
