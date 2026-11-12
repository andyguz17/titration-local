# Epic 01 · Reports service

Feature: `report-workbook` · Status: see `state.json`

## Goal

The service answers the Reports API: the report templates, the published analyses and their finished runs, what a run offers to a report, creating a report from the Executive briefing template, reading it, and writing a section whose numbers, tables and figures come from the run. A report stores references to its run and never a value.

## Why this is one testable unit

Everything is observable with curl against the titration service of the stack: status codes and JSON. No page is needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-workbook up
```

Open: `http://localhost:5562/health`. Ready when: it answers 200.

## Scenarios

Each scenario is observable from the outside. The stack seeds no report and no run: where a scenario needs a run, run the published analysis "Tests Pending at Discharge" once from Analyses › its Runs view and wait until it finishes.

### S1 · The template

- Given: the stack is up
- When: `GET http://localhost:5562/reports/templates` with `X-Organization-Id: northgate-health`
- Then: 200; `executive-briefing` has `availability` `ready` and four sections with a title and an intent; every other template has `availability` `later`

### S2 · Nothing is seeded

- Given: a stack whose volumes were just created
- When: `GET /reports` and `GET /reports/sources/analyses/tests-pending-at-discharge/runs`
- Then: `{"reports":[]}` and `{"runs":[]}`

### S3 · Create from a real run

- Given: "Tests Pending at Discharge" has one finished run
- When: `POST /reports` with the template, that analysis, that run and a title, then `GET /reports/{id}`
- Then: 201; the report is `draft`, version `1.0.0`, with four sections in state `empty` and the appendix "Sources"; `waitingFor` in the list reads "4 sections empty"

### S4 · Write a section with a number

- Given: that report and one number of the run
- When: `PUT /reports/{id}/sections/{sectionId}` with a text that holds the number as `{{ref}}`
- Then: 200; the section is `written`, its `bindings` hold the number with the value of the run and its source (output, analysis, version, run, data as of); the appendix lists that output

### S5 · A number the run does not have

- Given: the same report
- When: `PUT` a text with `{{nothing.here}}`
- Then: 422 with code `unknown_binding`; the section keeps its previous text

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-persistence-and-template` | L | none | Tables, domain and the Executive briefing template |
| `02-read-lists` | M | 01 | Templates, published analyses, runs, outputs of a run |
| `03-create-and-get-report` | M | 02 | Create report from template, get report, list reports |
| `04-section-text-and-bindings` | L | 03 | Update section text, bindings and their source, the Sources appendix |
