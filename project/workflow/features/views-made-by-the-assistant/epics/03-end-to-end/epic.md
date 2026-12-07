# Epic 03 · With data and no views, the Assistant answers

Feature: `views-made-by-the-assistant` · Status: see `state.json`

## Goal

On a stack whose HFS holds data and no views, a person asks the Assistant a question and gets an analysis instead of "your Organization has no data loaded" (issue #430). The views it made are listed in the Data segment. The copy and the READMEs say what is true now.

## Why this is one testable unit

A person types one question in a conversation and looks at the answer and at the list of views.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py views-made-by-the-assistant up
```

Open: http://localhost:5374. Ready when: the Shell shows. Load the sample without views as the first precondition of `tickets/01-assistant-guidance/validation.md` says.

## Scenarios

### S1 · A question on data that has no views

- Given: the slot's HFS holds the sample and `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/views` lists no view
- When: in a new conversation at http://localhost:5374, ask "How many laboratory orders were placed per month?"
- Then: the Assistant answers with numbers from the data (it does not say the Organization has no data, and does not send you to Data sources); `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/views` now lists at least one view

### S2 · The next question reuses

- Given: S1 was done
- When: in another new conversation, ask "Which laboratory tests are ordered most?"
- Then: an answer with numbers; the list of views has no second view over the same resource type with the same columns

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-assistant-guidance` | M | `01-data-shape/03-shape-tools`, `02-view-door/03-create-view-tool` | The Assistant knows the three tools and what they are for |
| `02-no-views-copy` | S | none | Honest copy in the Data segment when there are no views; pending row |
| `03-readmes` | S | `02-view-door/03-create-view-tool` | READMEs of titration, mcp and fhir-load |
