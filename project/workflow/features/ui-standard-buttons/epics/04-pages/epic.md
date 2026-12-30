# Epic 04 · The pages

Feature: `ui-standard-buttons` · Status: see `state.json`

## Goal

No page of the web draws a button of its own or forces the height, the padding or the text size of a standard button.

## Why this is one testable unit

A person opens the pages that had a button of their own (the name of an analysis, the name of a conversation, a playbook) and sees the same button as everywhere else.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py ui-standard-buttons up
```

Open: http://localhost:6074 (Storybook: http://localhost:6906). Ready when: Start shows the composer.

## Scenarios

### S1 · A page with its own button

- Given: a saved analysis open from the Library, then the list of conversations
- When: the person looks at the name of the analysis and at the control beside the name of a conversation
- Then: each is drawn like the same control on every other page: 4 px corners, a height of the table

### S2 · A playbook

- Given: a playbook open on Playbooks
- When: the person looks at every button of the page
- Then: each is 30, 28 or 26 px high; none is taller because its text wraps

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-page-buttons` | S | `01-standard-button/02-button-sizes` | The two hand-made buttons and the forced geometries of `apps/web` are replaced by the library's |
