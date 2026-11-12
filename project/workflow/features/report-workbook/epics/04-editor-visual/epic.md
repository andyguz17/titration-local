# Epic 04 · Editor, Visual

Feature: `report-workbook` · Status: see `state.json`

## Goal

Inside a report: the head with its badge and version, the views Editor and Document, the views line naming the analysis and the run, the Sections list with each section's state, and the selected section where the person writes. Typing = or pressing Insert switches the list to From the run; picking a number, a table or a figure places it at the cursor, and a selected number shows where it comes from.

## Why this is one testable unit

A person writes a sentence, places a number without typing it, reloads the page and finds both; the source strip names the output and the run they picked.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-workbook up
```

Open: `http://localhost:5574/reports`, then a report (create one with New report). Ready when: the Editor shows the Sections list.

## Scenarios

Each scenario is observable from the outside. The stack seeds no report and no run: where a scenario needs a run, run the published analysis "Tests Pending at Discharge" once from Analyses › its Runs view and wait until it finishes.

### S1 · A new report

- Given: a report just created
- When: the person looks at the Editor
- Then: Sections lists One-page summary, Three findings, Three actions, Measurement plan (each "Empty" with what it needs) and Sources; the selected section shows the template's intent in grey; Comments, History, Save version, Send for review, Draft with assistant, Add section, Ask to add and Key numbers are disabled with "Later"

### S2 · Write and find it again

- Given: the first section
- When: the person writes a sentence, waits a moment and reloads the page
- Then: the sentence is there and the section row no longer says "Empty"

### S3 · Place a number

- Given: the cursor in the text
- When: the person types =, sees the list switch to From the run with the numbers and picks one
- Then: the number appears dotted-underlined at the cursor, the list is back on Sections, and selecting the number opens a strip with its output, the analysis and version, the run and data as of, and "Open the analysis"

### S4 · Insert a table

- Given: the cursor on an empty line
- When: the person presses Insert › Table and picks a table
- Then: the table appears at full width with its source line under it

### S5 · A save that fails

- Given: the service stopped
- When: the person keeps typing
- Then: the text stays on screen and the section says it could not be saved, with Retry

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-report-frame` | M | `03-new-report/01` | Head, views, views line, Sections list, an empty section |
| `02-section-writing` | L | 01 | The Visual writing surface, the toolbar and saving as the person writes |
| `03-place-from-the-run` | L | 02 | = and Insert through From the run, the number with its source strip, tables and figures |
