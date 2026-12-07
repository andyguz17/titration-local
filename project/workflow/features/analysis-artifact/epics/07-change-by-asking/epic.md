# Epic 07 · An analysis is changed by asking

Feature: `analysis-artifact` · Status: see `state.json`

## Goal

With an analysis open, the person says what they want and the page changes in place: what it had stays, what is new is marked "New", and the header says "Updating" while the Assistant works.

## Why this is one testable unit

A person does it in the browser: ask for a change beside an open analysis and watch the page.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-artifact up
```

Open: http://localhost:5474. Ready when: the Start page shows the composer.

## Scenarios

### S1 · Ask for a change (S4 of the feature)

- Given: an analysis open that the Assistant made
- When: the person asks to add something to it
- Then: the header shows "Updating"; when the Assistant finishes, the page still has what it had and the new part carries "New"; the conversation's new answer ends with the row of the same analysis; after closing and reopening the analysis the mark is gone

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-update-in-place` | M | `05-panel/03-render-check` | Changing the open analysis; the mark New |
