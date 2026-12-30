# Epic 01 · The design, with new things only

Feature: `assistant-options-non-chart` · Status: see `state.json`

## Goal

The conversation-first canvas, the briefs and the pending rows show the choice for what is not a chart as the owner decided on 2026-12-15: only new things are offered, nothing stands for what the page has, nothing arrives ticked.

## Why this is one testable unit

It is checked by opening the canvas and reading two boards and two briefs; no product code is involved.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-options-non-chart up
```

Open: https://claude.ai/artifact/DgqrKKYf5xFRdbMAXcgBBm (the canvas; the stack is not needed for this epic). Ready when: the Analysis row shows.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line. No internals. These are the steps `/manual-validation` walks the person through.

### S1 · A22 offers new things only

- Given: the canvas "Titration · conversation first"
- When: the person opens board A22 in the Analysis row
- Then: the options are "Sent out or in house", "Day of discharge" and "Ordering clinician" (not possible); there is no "Period", "Hospital" or "Service" among them, no "On the page today", no "New · "; the buttons are "Cancel", "Add all" and "Add the 1 chosen"

### S2 · The board with something unticked is gone

- Given: the same row
- When: the person looks at the boards after A22
- Then: no board reads "leaves the page" or "Use the 3 chosen"; the board after choosing shows Version 2 with a fourth control at the top and the conversation line names only "Sent out or in house"

### S3 · The briefs say the same

- Given: the feature brief `docs/modules/02-analysis/assistant-options-non-chart/brief.md` on the branch
- When: the person reads it
- Then: it says options are only new things and that taking something off the page is asked in words; it has no "On the page today"

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-boards-only-new` | M | none | Redraw A22, delete the unticked board, adjust the board after choosing, bring briefs and pending rows in line |
