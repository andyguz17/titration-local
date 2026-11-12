# Epic 03 · The Assistant writes under a Plan

Feature: `report-assistant` · Status: see `state.json`

## Goal

Draft with assistant works. It puts a Plan in the Conversation, one step per section, and nothing is written until Approve plan. Then the Assistant writes each section in the page, the way the keyboard would, with numbers, tables and figures placed from the run; the row of the section says it is being written; what is written stays as unsaved changes. Stop and Continue behave as in Analysis.

## Why this is one testable unit

A person presses one button on a new report, approves the Plan and watches the sections fill; the Plan card, the section rows and the text are read on the page.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-assistant up
```

Open: `http://localhost:5274/reports`, then New report from the Executive briefing template. Ready when: the Editor shows every section "Empty" and "Draft with assistant" without "Later".

## Scenarios

Each scenario is observable from the outside. A report's text is not saved in this feature (issue #210): do not reload the page in the middle of a scenario.

### S1 · The Plan waits

- Given: a report just created, every section empty
- When: the person presses "Draft with assistant"
- Then: the Conversation shows the Plan card with one step per section, "Nothing changes until you approve.", Reject and Approve plan; every section is still "Empty"

### S2 · The Assistant writes

- Given: the Plan from S1
- When: the person presses Approve plan
- Then: one section at a time its row reads "Writing · step N of the Plan" and its text appears; written sections read "Unsaved changes" and their numbers are placed from the run (dotted underline); at the end the card shows every step done and the answer ends with its sources

### S3 · Stop and Continue

- Given: a second new report with its Plan approved and a step running
- When: the person presses Stop in the composer, then Continue
- Then: the card reads "Stopped after step N of M" with Continue; what was written stays; Continue goes on without a new approval

### S4 · Fix by asking

- Given: the written report from S2
- When: the person asks the Assistant to make the first paragraph of the summary shorter and confirms once
- Then: the summary changes in the page and reads "Unsaved changes"; no Accept per section ever appears

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-plan-steps-for-sections` | M | `02-assistant-knows-the-report/02-report-pages-and-context` | A Plan step may be a section of a report; the data-profile rule applies only to plans that build blocks |
| `02-report-page-tools` | M | `01-unsaved-changes/01-no-automatic-save`, `02-assistant-knows-the-report/02-report-pages-and-context` | The page tools of a report: read it, select a section, set the text of a section |
| `03-draft-with-assistant` | M | `03-assistant-writes-under-a-plan/01-plan-steps-for-sections`, `03-assistant-writes-under-a-plan/02-report-page-tools` | Draft with assistant, the section row while it is written, and what the Assistant knows about writing a section |
