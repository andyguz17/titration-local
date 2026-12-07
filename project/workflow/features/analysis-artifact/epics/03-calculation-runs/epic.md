# Epic 03 · Calculations run on request and keep their result

Feature: `analysis-artifact` · Status: see `state.json`

## Goal

A calculation of a page analysis can be asked for with parameter values. The service runs it where analyses already run (SQL on the hospital's data through the FHIR server, Python as a limited process), keeps the result with the date of its data, answers the same request again from what it kept, and says why in a person's words when it could not.

## Why this is one testable unit

Requests to the service on its port: ask for a calculation, read its result until it is ready, and see the numbers, the reuse, the refusals and the limits.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-artifact up
```

Open: titration at http://localhost:5462. Ready when: `GET http://localhost:5462/health` answers 200.

## Scenarios

### S1 · Ask and read

- Given: a page analysis with a calculation that counts the rows of a view
- When: the person asks for it and reads the result until it is no longer queued or running
- Then: the result is `ok` with one row, its count and a data date; asking again returns the same result without running

### S2 · Parameters are checked

- Given: a calculation that declares a `text` parameter
- When: the person asks for it without the value, then with an undeclared one, then with the value
- Then: the first two answer 422; the third is `ok`

### S3 · A failure reads as a sentence

- Given: a Python calculation whose code raises an error
- When: the person asks for it
- Then: the result is `failed` with a reason that starts with "Code failed"; other calculations still answer

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-run-calculations` | L | `02-analysis-model/02-write-calculation` | Ask for a SQL calculation with parameters, store and read its result |
| `02-reads-refresh-and-limits` | M | `01-run-calculations` | Python and reads between calculations, refresh, the cap, row windows |
