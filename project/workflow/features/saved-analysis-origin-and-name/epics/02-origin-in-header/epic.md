# Epic 02 · The origin in the header

Feature: `saved-analysis-origin-and-name` · Status: see `state.json`

## Goal

A person who opens a saved analysis reads under its name where it started: the playbook, the version of the playbook, and that it was changed here. The playbook's name is a link.

## Why this is one testable unit

It is read on one page: open a saved analysis from the Library and read the subtitle.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py saved-analysis-origin-and-name up
```

Open: http://localhost:5974. Ready when: the Start page shows.

## Scenarios

### S1 · The header says where it started

- Given: an analysis made from an installed playbook, changed once by the Assistant and saved to the Library
- When: the person opens it from the Library
- Then: the subtitle reads "Analysis · saved in the Library · started from the playbook <name> <version>, changed here" on one line; the name is a link that opens Playbooks; an analysis saved with no playbook reads "Analysis · saved in the Library · made by the Assistant, no playbook" 

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-saved-subtitle` | M | `01-rename-boards/01-draw-rename-states` | The subtitle of a saved analysis and the link |
| `02-stale-briefs` | S | none | Two briefs that say the origin is not recorded |
