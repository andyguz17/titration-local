# Epic 01 · Edit and Remove

Feature: `playbook-edit-installed` · Status: see `state.json`

## Goal

The detail of a playbook made here has two square icon buttons, a pencil that opens the studio on it and a bin that removes it. "Open in the studio" is gone.

## Why this is one testable unit

Everything is on the page Playbooks and in the studio it opens.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-edit-installed up
```

Open: http://localhost:5974. Ready when: the Start page shows. A test playbook is made and published with `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py <run> new` and then `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py <run> publish`; run the script without arguments to see the rest.

## Scenarios

### S1 · Edit

- Given: an installed playbook made here
- When: the person picks it on Playbooks and presses the pencil "Edit this playbook"
- Then: the studio opens on that playbook, with its analyses as tabs

### S2 · What is installed stays

- Given: that studio
- When: the person asks for a change and goes back to Playbooks without publishing
- Then: the playbook is still installed at the version it had

### S3 · A Helios playbook

- Given: an installed playbook made by Helios
- When: the person picks it
- Then: there is a bin "Remove" and no pencil

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-head-controls` | S | none | The pencil and the bin in the head |
