# Epic 05 · Source

Feature: `report-workbook` · Status: see `state.json`

## Goal

Visual | Source in the section head are two views of the same text. Source is a writing surface for Markdown: proportional type, no line numbers, the Markdown marks in muted grey, each number as a soft token in braces, each table or figure as one line. What is written in one view shows in the other.

## Why this is one testable unit

A person switches the control, sees the number they placed as a token, edits a word, switches back and sees the word changed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-workbook up
```

Open: `http://localhost:5574/reports`, a report with a written section. Ready when: the section head shows Visual | Source.

## Scenarios

Each scenario is observable from the outside. The stack seeds no report and no run: where a scenario needs a run, run the published analysis "Tests Pending at Discharge" once from Analyses › its Runs view and wait until it finishes.

### S1 · The same text

- Given: a section with a sentence, a placed number and a table
- When: the person chooses Source
- Then: the sentence as Markdown, the number as a token in braces and the table as one `::table` line

### S2 · Edit in Source

- Given: Source
- When: the person changes a word and chooses Visual
- Then: the word is changed in Visual and the number and table are intact

### S3 · Insert in Source

- Given: the cursor on an empty line in Source
- When: the person presses Insert › Table and picks a table
- Then: a new `::table` line at the cursor; in Visual the table is there at full width

### S4 · A token that is not of the run

- Given: Source
- When: the person types `{{nothing.here}}` and waits
- Then: the section says it could not be saved and why; the text stays for the person to fix

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-markdown-writing-surface` | L | none | The Markdown writing surface in `@helios/ui` |
| `02-source-view` | M | 01, `04-editor-visual/03` | The Source view of a section, in step with Visual |
