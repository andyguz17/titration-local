# Epic 03 · The options inside the analysis

Feature: `assistant-options` · Status: see `state.json`

## Goal

When the Assistant offers options, the person sees them inside the page of the analysis, at the place where they will go, drawn with their data and following the page's filters. They tick, the button counts, and Add the N chosen, Add all or Cancel answers the Assistant. The composer says a choice is waited for.

## Why this is one testable unit

Everything is seen and done in the web: the block, the ticks, the count, the three buttons, a reload.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-options up
```

Open: http://localhost:5774. Ready when: the Start page shows the composer.

## Scenarios

### S1 · The block is in the analysis

- Given: an analysis on version 1 open on the right
- When: the person sends "Show me other ways to compare the genders"
- Then: the panel on the right shows, inside the page, a block with a dashed border labelled "The Assistant is waiting for your choice · not in the analysis yet", with the page of the analysis above it; nothing is ticked; the primary button reads "Add the chosen" and is disabled; the composer's placeholder is "Or say which one you want in your own words"

### S2 · The count follows the ticks

- Given: the block shown
- When: the person presses anywhere on two options, then unticks one
- Then: the button reads "Add the 2 chosen", then "Add the 1 chosen"; a ticked option has the accent border

### S3 · The options wait across a reload

- Given: the block shown
- When: the page is reloaded
- Then: the block is shown again in the same place with nothing ticked

### S4 · Cancel

- Given: the block shown
- When: the person presses Cancel
- Then: the block goes, the version line still reads Version 1, the composer shows "Ask, or say what to change on the right"

### S5 · Add

- Given: the block shown with one option ticked
- When: the person presses "Add the 1 chosen"
- Then: the block goes, and when the Assistant finishes the version line reads Version 2

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| ``01-ui-option-parts`` | M | `01-design-fold/01-boards-in-place` | The block and one option in `@helios/ui` |
| ``02-frame-draws-options`` | L | `03-options-in-the-page/01-ui-option-parts`, `02-offer-and-wait/01-offer-options-tool` | The frame draws the block inside the page |
| ``03-panel-and-composer`` | M | `03-options-in-the-page/02-frame-draws-options`, `02-offer-and-wait/02-answer-the-offer` | Contract, store, panel, composer, answered line |
