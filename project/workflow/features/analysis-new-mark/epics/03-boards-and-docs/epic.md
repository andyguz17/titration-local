# Epic 03 · Boards and documents in line

Feature: `analysis-new-mark` · Status: see `state.json`

## Goal

Board A9 draws the tag "New in version 2" and the count on the line under the header, the briefs no longer describe the orb, the dots, Seen or the foot button as what the product does, and the pending rows this feature settles are closed.

## Why this is one testable unit

It is checked by opening board A9 in the canvas "Titration · conversation first" (https://claude.ai/artifact/DgqrKKYf5xFRdbMAXcgBBm) and by reading three documents.

## Start

No server is needed. The orchestrator publishes the canvas after this epic's commit (sources from the branch) and deletes the proposal canvas.

## Scenarios

### S1 · Board A9

- Given: the canvas "Titration · conversation first" open
- When: you look at board A9
- Then: the new part carries the tag "New in version 2", and the line under the header says "1 new in this version"

### S2 · The briefs

- Given: `docs/modules/02-analysis/analysis-versions/brief.md` and `docs/modules/02-analysis/analysis-artifact/brief.md`
- When: you read what they say about a new part
- Then: both point to the rule and the tag of `analysis-new-mark`; neither describes the orb, the dots, Seen or the foot button as current

### S3 · Pending rows

- Given: `docs/design/05-pending.md`
- When: you read rows 262, 319, 320, 334 and 335
- Then: 262 is done; 319 no longer lists A9; 320 no longer lists "2 new in this version" nor the click after the last part; 334 is open; 335 is done

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-boards-and-briefs` | S | none | A9 redrawn, reference pictures, briefs, pending rows, artifacts registry |
