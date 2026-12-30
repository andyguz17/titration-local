# Epic 04 · Rename by hand

Feature: `saved-analysis-origin-and-name` · Status: see `state.json`

## Goal

A person changes the name of an analysis by a double click on it in the header. The new name shows in the Library; a name a sibling has is not kept and the person is told why; from then on the Assistant leaves the name alone.

## Why this is one testable unit

It is done on one page with the mouse and the keyboard, and read back in the Library.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py saved-analysis-origin-and-name up
```

Open: http://localhost:5974. Ready when: the Start page shows.

## Scenarios

### S1 · Rename, and a name that is taken

- Given: two analyses saved from the same playbook
- When: the person opens one, double clicks its name, types a new name and presses Enter; then double clicks again, types the other analysis's name and presses Enter
- Then: the first time the header and the Library show the new name; the second time the box stays open with "Another analysis from this playbook already has that name." under it, and Escape leaves the analysis with the name it had

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-editable-title` | S | `01-rename-boards/01-draw-rename-states` | The title of the artifact header edited in place |
| `02-rename-in-header` | M | `04-rename-by-hand/01-editable-title`, `03-self-naming/02-sibling-names` | Rename in the analysis header; a name taken; Save refused |
