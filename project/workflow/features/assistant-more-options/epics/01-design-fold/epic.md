# Epic 01 · The approved design in the canvas and the briefs

Feature: `assistant-more-options` · Status: see `state.json`

## Goal

The conversation-first canvas shows A21 as approved in the briefing: more options as a new page of the block inside the analysis, with page dots, the line of what is chosen and Cancel; a new board shows the first page after going back. The feature brief and the module brief say the same.

## Why this is one testable unit

Someone opens the canvas and the two briefs and reads the boards and the decisions; no code is involved.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-more-options up
```

Open: http://localhost:5774. Ready when: the page shows the start of a new conversation.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line. No internals. These are the steps `/manual-validation` walks the person through.

### S1 · A21 in the canvas

- Given: the canvas "Titration · conversation first" open on the Analysis row
- When: the person opens A21
- Then: the options are inside the page of the analysis in a dashed block; under them two page dots, the second one long and in the accent colour; a line "3 chosen" with three names; the buttons Cancel, "Add these 3 + 2 chosen" and "Add the 3 chosen"; no band and no "Back to the analysis"

### S2 · The first page

- Given: the same row
- When: the person opens the last board of the row
- Then: it shows the first four options with two ticked, the first dot long, and the middle button "Add these 4 + 1 chosen"

### S3 · The brief follows

- Given: `docs/modules/02-analysis/assistant-more-options/brief.md` open
- When: the person reads Behaviour and Design gaps
- Then: they describe pages and dots, not a grey line with a chevron, and the gaps settled in the briefing are gone

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| ``01-boards-more-options`` | M | none | Fold the proposal into the generator, regenerate, update the briefs, the pictures and the pending rows |
