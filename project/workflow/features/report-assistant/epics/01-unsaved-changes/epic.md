# Epic 01 · Unsaved changes in Report

Feature: `report-assistant` · Status: see `state.json`

## Goal

Report follows the Analysis standard for saving: nothing is saved without the person deciding it. What is typed in a section stays in the page as an unsaved change, the section head says so, and leaving the report asks first. The save control itself is not part of this feature (issue #210), so a report's text does not survive a reload yet.

## Why this is one testable unit

A person opens a report in the browser, types, moves around and tries to leave; everything is read on the page and in the browser's network list.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-assistant up
```

Open: `http://localhost:5274/reports`, then a report (create one with New report). Ready when: the Editor shows the Sections list.

## Scenarios

Each scenario is observable from the outside. A report's text is not saved in this feature (issue #210): do not reload the page in the middle of a scenario.

### S1 · Typing leaves unsaved changes

- Given: a report created from the template, open in the Editor
- When: the person types a sentence in "One-page summary"
- Then: the section head reads "Unsaved changes"; "Save version" is still disabled with "Later"; nothing was sent to save it

### S2 · The text stays while the report is open

- Given: the sentence from S1
- When: the person selects another section, opens Document and comes back to the Editor
- Then: the sentence is in the Document and still in its section in the Editor

### S3 · Leaving asks first

- Given: the sentence from S1
- When: the person presses "Reports" above the title
- Then: a question about the unsaved changes appears; staying keeps the text; leaving goes to the library and the section is "Empty" when the report is opened again

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-no-automatic-save` | M | none | Section text is no longer saved by itself; it stays as unsaved changes with the Analysis block head |
| `02-leave-guard` | S | `01-unsaved-changes/01-no-automatic-save` | Leaving a report with unsaved changes asks first, with the guard Analysis uses |
