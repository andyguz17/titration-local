# Epic 04 · One-shot Describe it

Feature: `analysis-one-shot` · Status: see `state.json`

## Goal

On a clean installation, a person writes what they want in New analysis › Describe it to the Assistant, reads a Plan whose last step saves version 0.1 and runs the analysis, approves it once, and ends up in the Editor with every block run and showing a result, useful blocks in the Document, History 1 and Runs 1, and a closing line that states exactly that, read from the data. When the request is about tests pending at discharge, the Plan reflects what matters in that kind of analysis (rates with the right denominator, which tests, when they were ordered, what happened next) without any fixed block list; a request about another subject gets none of that knowledge.

## Why this is one testable unit

The person starts from an empty Organization with data in HFS, writes one description, approves one Plan and looks at the Editor, the Document, History and Runs. Nothing else is needed to judge it.

## Start

```sh
cd apphost && aspire run -- --Assistant:Enabled=true
```

Open: http://localhost:5174/analyses/new. Ready when: the page shows the two ways to start. HFS holds the Northgate data (`packages/fhir-load/README.md`); the Organization has no analyses (fresh volume, sample option off).

## Scenarios

### S1 · One description, one approval, a working analysis

- Given: New analysis, Describe it selected
- When: the person writes "I want to understand which lab tests are still pending when patients are discharged: how often it happens, by service line and week, which tests are most often pending, and how long they take to come back" and presses Draft the analysis, then Approve plan
- Then: the Plan card shows a name, at most 7 block steps and a last step that reads "Save version 0.1 and run the analysis"; the page moves to the Editor; every step ends with a line containing "ran"; at the end every block in the list shows a data line (no "Not run yet"), the Document segment shows blocks with results, History lists v0.1, Runs lists one run, and the Assistant's last line reads like "6 blocks, 6 ran ok · version 0.1 saved · 1 run · 5 in the Document". No question was asked along the way.

### S2 · Knowledge that informs without imposing

- Given: the Plan card from S1 before approval
- When: the person reads the steps
- Then: the steps speak of discharges as the denominator, pending rate by week and service line, the tests most often pending, and hours to result or never resulted; no step lists raw rows of the pending view as a Document block.

### S3 · Another subject, no TPAD talk

- Given: New analysis, Describe it
- When: the person writes "Show me how many lab results each ordering provider produced per month, and the busiest weekday" and drafts
- Then: the Plan has nothing about discharge, pending tests or send-outs; it uses the orders and providers data; after approval it ends the same way as S1 (every block run, v0.1, one run).

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-tpad-analysis-type-skill` | M | `01-knowledge-library/03` | The first `analysis-types` skill, written from the research note; the orchestrator loads it when the request is about it and passes it to the block author |
| `02-describe-it-ends-saved-and-run` | M | `03-blocks-that-run/03`, `01` | Describe it's Plan ends with "Save version 0.1 and run the analysis"; steps run blocks; documents inform each step; closing line |
