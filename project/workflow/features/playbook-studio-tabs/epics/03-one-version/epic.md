# Epic 03 · One version

Feature: `playbook-studio-tabs` · Status: see `state.json`

## Goal

The studio shows one number, the one people install. Each thing asked for is one change of the draft, listed with what it did and when; the person can look at an earlier one and continue from it.

## Why this is one testable unit

The version line and its list are on the studio's page; asking, looking back and publishing are done by the person there.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-studio-tabs up
```

Open: http://localhost:6074. Ready when: the Start page shows. Test playbooks are made with `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py <run> new` (it prints the address of the studio) and removed with `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py <run> clean`.

## Scenarios

### S1 · A change

- Given: a draft never published
- When: the person asks "Add a short second paragraph"
- Then: the line reads "Version 1.0.0 · draft", what was done and the time

### S2 · The list

- Given: a draft with three changes
- When: the person opens the version control
- Then: the three changes show newest first, with a time and no number

### S3 · Continue from an earlier one

- Given: that list
- When: the person opens an earlier change and asks for something
- Then: the panel showed it read-only; the answer builds on it, as the newest change of the draft

### S4 · Publish and change again

- Given: a draft
- When: the person publishes, then asks for a change
- Then: "Version 1.0.0", then "Version 1.1.0 · draft"; people still get 1.0.0

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-record-each-change` | L | none | titration keeps each change of a draft |
| `02-continue-from-an-earlier-change` | M | `03-one-version/01-record-each-change` | Continue from a change, for the service and the Assistant |
| `03-version-line-and-list` | M | `03-one-version/02-continue-from-an-earlier-change`, `02-tabs/04-tabs-and-panel` | The line and the list in the studio |
