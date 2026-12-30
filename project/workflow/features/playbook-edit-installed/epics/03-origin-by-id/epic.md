# Epic 03 · The playbook of an analysis, by id

Feature: `playbook-edit-installed` · Status: see `state.json`

## Goal

A saved analysis or a report knows its playbook by id. A renamed playbook shows its new name everywhere, and its analyses stay together.

## Why this is one testable unit

The person renames a playbook, publishes, and reads the Library and the header of an analysis.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-edit-installed up
```

Open: http://localhost:5974. Ready when: the Start page shows. A test playbook is made and published with `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py <run> new` and then `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py <run> publish`; run the script without arguments to see the rest.

## Scenarios

### S1 · A new name

- Given: two saved analyses that started from a playbook
- When: the person renames the playbook in the studio and publishes
- Then: the Library shows one group with the new name and both analyses

### S2 · The header

- Given: the same
- When: the person opens one of them
- Then: the header names the playbook by its new name, and the name opens that playbook on Playbooks

### S3 · Search

- Given: the same
- When: the person searches the Library for the new name
- Then: both analyses are found

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-origin-keeps-the-playbook-id` | L | none | titration records the id and reads the name from the playbook |
| `02-library-and-links-by-id` | S | `03-origin-by-id/01-origin-keeps-the-playbook-id` | The web groups and links by id |
