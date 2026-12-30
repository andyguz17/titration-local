# Epic 01 · The design, up to date

Feature: `assistant-options-non-chart` · Status: see `state.json`

## Goal

The conversation-first canvas and the briefs show the choice for what is not a chart as approved on 2026-12-15: A22 inside the analysis with Cancel and "Use the 4 chosen", one board with something unticked, one board after choosing.

## Why this is one testable unit

It is checked by opening the canvas and reading three boards and two briefs; no product code is involved.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-options-non-chart up
```

Open: https://claude.ai/artifact/DgqrKKYf5xFRdbMAXcgBBm (the canvas; the stack is not needed for this epic). Ready when: the Analysis row shows.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line. No internals. These are the steps `/manual-validation` walks the person through.

### S1 · A22 in the new form

- Given: the canvas "Titration · conversation first"
- When: the person opens board A22 in the Analysis row
- Then: the options are inside the analysis under its three controls, with the label "The Assistant is waiting for your choice · the page is unchanged until you choose", "Cancel" and "Use the 4 chosen"; there is no band and no "Back to the analysis"

### S2 · The two new boards

- Given: the same row
- When: the person goes to its last two boards
- Then: one shows Hospital unticked with "2 on the page today, 1 new chosen. Hospital leaves the page." and "Use the 3 chosen"; the other shows Version 2 with a fourth control at the top

### S3 · The proposal is gone

- Given: the list of artifacts
- When: the person looks for "Analysis · proposal 2026-12-15 · options for filters"
- Then: it does not exist

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-boards-options-not-charts` | M | none | Fold the approved proposal into the generator, regenerate, bring the briefs in line |
