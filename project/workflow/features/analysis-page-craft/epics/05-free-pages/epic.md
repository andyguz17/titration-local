# Epic 05 · Pages drawn freely from a simple question

Feature: `analysis-page-craft` · Status: see `state.json`

## Goal

With no playbook installed and a plain question, the Assistant composes a page with drawing and animation of its own, in harmony with Titration, and can read the pages of playbooks and of the Library as references.

## Why this is one testable unit

A person asks one plain question in a fresh Organization and looks at the page.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-page-craft up
```

Open: http://localhost:5774. Ready when: the Start page of Titration shows and a new Conversation can be opened.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line.

### S1 · A plain question, a composed page

- Given: no playbook installed, nothing in the Library
- When: you send `How many laboratory reports are there by status, and how did that change by month?`
- Then: the analysis shows drawing of its own (not a plain list of numbers), moves when it appears, and follows light and dark when you toggle the theme

### S2 · References are data

- Given: the same Conversation
- When: you send `Which pages can you read as references? List their titles.`
- Then: the titles include "Tests Pending at Discharge"

### S3 · The person's reference comes first

- Given: an image of a dashboard you like
- When: you attach it and send `Redo this analysis following the attached reference`
- Then: the new version follows the reference's arrangement and colours

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-frame-allows-page-styles` | M | `02-server-page-check/03-assistant-drives-renderer` | A page may carry its own styles and animations |
| `02-read-reference-pages` | M | none | The Assistant can read the page of a playbook or of an analysis in the Library |
| `03-page-guidance` | M | `05-free-pages/01-frame-allows-page-styles`, `05-free-pages/02-read-reference-pages`, `04-assistant-sight/03-fix-only-broken-guidance` | The Assistant's guidance for a page: free drawing, its best creative work, references first |
