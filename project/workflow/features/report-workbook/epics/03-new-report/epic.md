# Epic 03 · New report

Feature: `report-workbook` · Status: see `state.json`

## Goal

New report is one page: the templates on the left with Executive briefing ready, and on the right what the template is, step 1 the published analyses, step 2 the finished runs of the chosen one, the title, and Create report, which opens the Editor of the new report with every section empty.

## Why this is one testable unit

A person follows the page from the library to the Editor and sees the report they just named; without a published analysis or a run the page says so and Create waits.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-workbook up
```

Open: `http://localhost:5574/reports/new`. Ready when: the page shows "New report".

## Scenarios

Each scenario is observable from the outside. The stack seeds no report and no run: where a scenario needs a run, run the published analysis "Tests Pending at Discharge" once from Analyses › its Runs view and wait until it finishes.

### S1 · Create in two steps

- Given: "Tests Pending at Discharge" is published and has one finished run
- When: the person keeps Executive briefing, chooses that analysis, its run, writes a title and presses Create report
- Then: the Editor opens on the new report: Draft, version 1.0.0, five rows in Sections with the first four "Empty", and the views line names the analysis and the run

### S2 · No run yet

- Given: a published analysis that never ran
- When: the person chooses it in step 1
- Then: step 2 reads "This analysis has no runs yet. Run it in Analyses, then come back." and Create report is disabled

### S3 · What waits for a later release

- Given: the page
- When: the person looks at Approver, Copy an earlier report, Start empty and the other templates
- Then: each is in its place, disabled, and reads "Later release"

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-new-report-page` | M | `02-library/02` | The New report page, its two steps and its empty states |
