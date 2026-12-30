# Epic 02 · An option with nothing to draw

Feature: `assistant-options-non-chart` · Status: see `state.json`

## Goal

An open request that is not about a chart gets options in the same block: each a tick box, a name and one line, with no drawing and no empty place for one. The person ticks and the Assistant changes the page.

## Why this is one testable unit

Everything happens in the conversation page: the person asks, reads the block inside the analysis, ticks and presses.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-options-non-chart up
```

Open: http://localhost:5774. Ready when: the page shows the start of a new conversation.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line. No internals. These are the steps `/manual-validation` walks the person through.

### S1 · Options without a drawing

- Given: an analysis at Version 1
- When: the person writes "What else could this page explain? Let me choose, by name only, nothing drawn"
- Then: a block shows inside the analysis with options that have a tick box, a name and one line each, none with a chart or an empty box; nothing is ticked; the version line reads "Version 1"

### S2 · The texts fit a choice with nothing drawn

- Given: the options of S1
- When: the person reads the foot and the field
- Then: there is no "Drawn with your data. Hover a chart to read its values."; the field reads "None of these? Say what you want instead"

### S3 · Choosing

- Given: the options of S1, one ticked
- When: the person presses "Add the 1 chosen"
- Then: the block is gone, the page shows what was chosen and the version line reads "Version 2"

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-offer-without-drawing` | M | none | The Assistant can offer an option that is possible and has nothing to draw |
| `02-frame-without-drawing` | M | 01 | The web takes it and shows it with no drawing |
| `03-ui-neutral-field` | S | none | The block's texts when no option has a drawing |
