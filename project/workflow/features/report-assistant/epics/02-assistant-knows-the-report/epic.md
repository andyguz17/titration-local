# Epic 02 · The Assistant knows the report

Feature: `report-assistant` · Status: see `state.json`

## Goal

Ask on a report opens the Conversation with that report as its context. The Assistant can read the report and the outputs of its run, through the queries the page itself uses, and answers with its sources. When asked for a number the run does not offer, it says the number is not an output of this run and offers to open the analysis.

## Why this is one testable unit

A person presses Ask on a report and asks two questions; the answers, the context chip and the sources line are read in the Conversation.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-assistant up
```

Open: `http://localhost:5274/reports`, then a report (create one with New report). Ready when: the head of the report shows Ask.

## Scenarios

Each scenario is observable from the outside. A report's text is not saved in this feature (issue #210): do not reload the page in the middle of a scenario.

### S1 · The report is the context

- Given: a report open in the Editor
- When: the person presses Ask
- Then: the Conversation opens and the context chip names the report

### S2 · What the run offers

- Given: the Conversation from S1
- When: the person asks which outputs the run of this report offers
- Then: the answer names tables and numbers of the run and ends with a sources line

### S3 · Not an output of this run

- Given: the Conversation from S1
- When: the person asks to add the 30-day readmission rate to the summary
- Then: the answer says it is not an output of this run and offers to open the analysis; no Plan appears and the section stays as it was

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-report-queries-as-tools` | M | none | The Report queries of the titration service become read-only tools of the Assistant |
| `02-report-pages-and-context` | M | `02-assistant-knows-the-report/01-report-queries-as-tools` | The Editor and the Document are page kinds with their guide; the report is the context chip |
