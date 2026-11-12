# Epic 06 · Document

Feature: `report-workbook` · Status: see `state.json`

## Goal

Document shows the report as readers will see it: the index of sections on the left, the text at reading width, tables and figures at full width with their source line, the Sources appendix at the end. Home no longer shows a report that does not exist.

## Why this is one testable unit

A person opens the Document of a report they wrote and reads it top to bottom; on Home they see their real report or no report at all.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-workbook up
```

Open: `http://localhost:5574/reports`, a report, then Document. Ready when: the index of sections shows on the left.

## Scenarios

Each scenario is observable from the outside. The stack seeds no report and no run: where a scenario needs a run, run the published analysis "Tests Pending at Discharge" once from Analyses › its Runs view and wait until it finishes.

### S1 · Read the report

- Given: a report with two written sections, one with a table, and two empty
- When: the person chooses Document
- Then: the index lists the five sections; the text reads at reading width; the table is wider than the text with its source line; each empty section shows its intent in grey

### S2 · Back to writing

- Given: the Document of a draft
- When: the person presses Edit next to a section title
- Then: the Editor opens on that section

### S3 · Home tells the truth

- Given: a stack with no report
- When: the person opens Home
- Then: no row about "Q3 2026 Executive Briefing"

### S4 · Home shows a real report

- Given: a report just created
- When: the person opens Home
- Then: the report is under the recent items by its own title and opens when selected

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-document-view` | M | `04-editor-visual/03` | The Document view and the feature's status lines |
| `02-home-real-reports` | S | `01-reports-service/03` | Home reads real reports instead of fixed rows |
