# Epic 02 · Only new things

Feature: `assistant-options-non-chart` · Status: see `state.json`

## Goal

An open request that is not about a chart gets options in the same block as charts: each a tick box, a name and one line. Every option is something the page does not have; none arrives ticked. The person ticks, presses "Add the N chosen" and the page becomes the next version. Taking something off the page is asked in words.

## Why this is one testable unit

Everything happens in the conversation page: the person asks, reads the block inside the analysis, ticks and presses.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-options-non-chart up
```

Open: http://localhost:5774. Ready when: the page shows the start of a new conversation.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line. No internals. These are the steps `/manual-validation` walks the person through.

### S1 · Options without a drawing, none ticked

- Given: an analysis at Version 1, made with "Make an analysis of the patients by gender, with one sentence and one table, and at the top of the page a choice to pick the gender"
- When: the person writes "What else could this page explain? Let me choose, by name only, nothing drawn"
- Then: a block shows inside the analysis with options that have a tick box, a name and one line each, none with a chart or an empty box; nothing is ticked; no line starts with "On the page today" or "New · "; no option is the sentence, the table or the gender choice the page has; the version line reads "Version 1"

### S2 · The texts fit a choice with nothing drawn

- Given: the options of S1
- When: the person reads the label, the foot and the field
- Then: the label reads "The Assistant is waiting for your choice · not in the analysis yet"; there is no "Drawn with your data. Hover a chart to read its values."; the field reads "None of these? Say what you want instead"; the buttons are "Cancel", "Add all" and "Add the chosen"

### S3 · Choosing

- Given: the options of S1, one ticked
- When: the person presses "Add the 1 chosen"
- Then: the block is gone, the page shows what was chosen and the version line reads "Version 2"

### S4 · Asking to filter offers no existing choice

- Given: another analysis made the same way, at Version 1
- When: the person writes "I want to be able to filter this"
- Then: the options do not include the gender choice the page has; nothing is ticked; there is no "On the page today", no "leaves the page" and no "Use the"

### S5 · Taking something off is asked in words

- Given: the analysis of S4 with its options cancelled ("Cancel"), at Version 1
- When: the person writes "Take the gender choice off the page"
- Then: no options show; the page has no gender choice at its top and the version line reads "Version 2"

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-offer-only-new` | M | none | The Assistant's offer and the result of a choice no longer know an option on the page |
| `02-ui-plain-block` | M | none | The block loses the form for a choice with something on the page |
| `03-web-no-ticks-on-arrival` | S | 01, 02 | The web no longer carries or ticks an option on the page |
| `04-assistant-guidance` | S | 01 | The Assistant is told to offer only what the page does not have |
