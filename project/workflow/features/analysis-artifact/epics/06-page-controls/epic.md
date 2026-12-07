# Epic 06 · Controls in the page ask for what they need

Feature: `analysis-artifact` · Status: see `state.json`

## Goal

A control the Assistant put in a page (a choice of service, a period, a refresh) asks for a calculation with other values, and only the parts that use it are calculated again. Nothing here involves the Assistant: it is the stored code running.

## Why this is one testable unit

A person does it in the browser on an analysis that is already made: pick a value, watch one part change, and see that the rest stayed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-artifact up
```

Open: http://localhost:5474. Ready when: the Start page shows the composer.

## Scenarios

### S1 · A choice (S3 of the feature)

- Given: an analysis open whose page has a choice
- When: the person picks another value
- Then: the part that depends on it shows its loading state and then the value for that choice; the other parts do not change, and the Assistant does nothing

### S2 · Try again

- Given: a part that says it could not be calculated
- When: the person presses Try again
- Then: that part alone is calculated again

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-controls-and-requests` | M | `05-panel/02-live-fill`, `03-calculation-runs/02-reads-refresh-and-limits` | Parameters from the page, refresh, reuse and the refusal for too many |
