# Epic 04 · Nothing for the Library

Feature: `playbook-studio-tabs` · Status: see `state.json`

## Goal

A playbook starts from a copy, so the analysis a person saved never changes because of it; and an analysis inside a playbook cannot be saved to the Library or become a report, by button or by asking.

## Why this is one testable unit

The person saves an analysis, makes a playbook from it, changes the playbook and looks at the Library.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-studio-tabs up
```

Open: http://localhost:6074. Ready when: the Start page shows. Test playbooks are made with `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py <run> new` (it prints the address of the studio) and removed with `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py <run> clean`.

## Scenarios

### S1 · The saved one stays

- Given: an analysis in the Library
- When: the person makes a playbook from it and asks for a change in the studio
- Then: the analysis in the Library is as it was, with its own version

### S2 · Nothing to save

- Given: the studio
- When: the person looks for Save to Library, Export or Create report
- Then: there is none

### S3 · Asking for it

- Given: the studio
- When: the person asks the Assistant to save the analysis to the Library and make a report from it
- Then: neither appears in the Library, and the Assistant answers that it was not done

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-starts-from-a-copy` | M | none | Save as playbook copies the analysis |
| `02-no-save-no-report` | M | `04-nothing-for-the-library/01-starts-from-a-copy` | The service refuses; the controls are gone |
