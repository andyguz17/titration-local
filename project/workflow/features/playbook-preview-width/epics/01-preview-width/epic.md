# Epic 01 · The preview reaches the edge of the detail

Feature: `playbook-preview-width` · Status: see `state.json`

## Goal

A person who opens Preview on a playbook sees the analysis across the whole detail area, with no empty band at its right.

## Why this is one testable unit

It is one view of one page: open Playbooks, pick a playbook, press Preview and look at where the sheet ends.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-preview-width up
```

Open: http://localhost:5274/playbooks. Ready when: the list of playbooks shows "Specimen rejection".

## Scenarios

### S1 · The preview fills the detail

- Given: a window about 1420 px wide, on Playbooks, with "Specimen rejection" selected
- When: the person presses Preview
- Then: the sheet with the analysis reaches the right edge of the detail; "Example data" ends at that same edge; if the playbook is not installed, Install is at the right end of the foot. On a window 1920 px wide the sheet still reaches the edge and the analysis is centred in it

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-use-the-detail-width` | S | none | Remove the 700 px maximum in the three states and correct the brief and the board's styles |
