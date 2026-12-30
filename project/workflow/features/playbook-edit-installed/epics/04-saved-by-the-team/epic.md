# Epic 04 · What the team saved

Feature: `playbook-edit-installed` · Status: see `state.json`

## Goal

The detail of a playbook made here says how many analyses the team saved from it and links to the Library.

## Why this is one testable unit

The person saves analyses and reads the line on Playbooks.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-edit-installed up
```

Open: http://localhost:5974. Ready when: the Start page shows. A test playbook is made and published with `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py <run> new` and then `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py <run> publish`; run the script without arguments to see the rest.

## Scenarios

### S1 · Two

- Given: two saved analyses that started from a playbook made here
- When: the person opens its detail
- Then: under its analyses: "Your team saved 2 analyses that started from this playbook. See them in the Library"; the link opens the Library

### S2 · None

- Given: a playbook made here that nobody saved from
- When: the person opens its detail
- Then: there is no such line

### S3 · After a new name

- Given: the playbook of S1, renamed and published
- When: the person opens its detail
- Then: the line still says 2

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-count-and-line` | M | `01-edit-and-remove/01-head-controls`, `03-origin-by-id/01-origin-keeps-the-playbook-id` | The count, the line and the link |
