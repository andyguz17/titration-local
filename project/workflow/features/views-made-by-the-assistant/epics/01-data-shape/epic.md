# Epic 01 · The shape of the data

Feature: `views-made-by-the-assistant` · Status: see `state.json`

## Goal

titration answers what the Organization's data looks like (which resource types hold data and how many, which elements are filled, which coded values are common), and the Assistant has two tools that read it. No resource and no value of a name, identifier or free text is ever in the answer.

## Why this is one testable unit

A person asks titration two addresses with `curl` and compares the counts with HFS's own; no page and no Assistant are needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py views-made-by-the-assistant up
```

Open: http://localhost:5374. Ready when: the Shell shows. Load the sample without views as the first precondition of any validation file of this epic says.

## Scenarios

### S1 · What data is there

- Given: the slot's HFS holds the Northgate sample and no views
- When: `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/data/shape`
- Then: a list with `Patient`, `Encounter`, `ServiceRequest`, `Observation` and their counts, the same numbers HFS gives for `<Type>?_summary=count`; no type with count 0

### S2 · What a kind of record looks like

- Given: the same
- When: `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/data/shape/Observation`
- Then: the elements that are filled with how many of the sampled records hold each, and the frequent codes of its coded elements with counts; no patient name, identifier or date value anywhere in the answer

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-resource-counts` | M | none | titration answers the resource types that hold data and their counts |
| `02-resource-shape` | M | `01-resource-counts` | titration answers filled elements and frequent coded values of one type |
| `03-shape-tools` | S | `02-resource-shape` | Two read-only tools for the Assistant |
