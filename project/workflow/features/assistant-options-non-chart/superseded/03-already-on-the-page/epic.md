# Epic 03 · What the page already has

Feature: `assistant-options-non-chart` · Status: see `state.json`

## Goal

When the person asks something open about what the page lets them choose, the options include what the page has today, ticked. The foot counts what stays and what is new and names what leaves. One button makes the page have exactly what is ticked, as the next version; Cancel changes nothing.

## Why this is one testable unit

Everything happens in the conversation page: the person asks, reads the block, ticks, presses, and reads the top of the analysis and the version line.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-options-non-chart up
```

Open: http://localhost:5774. Ready when: the page shows the start of a new conversation.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line. No internals. These are the steps `/manual-validation` walks the person through.

### S1 · What the page has arrives ticked

- Given: an analysis at Version 1 with one choice at its top (asked for when making it: "…and at the top of the page a choice to pick the gender")
- When: the person writes "I want to be able to filter this"
- Then: a block shows inside the analysis labelled "The Assistant is waiting for your choice · the page is unchanged until you choose"; the option for the choice the page has is ticked and its line starts "On the page today · "; the others start "New · " and are not ticked, or read "Not possible with your data"; none has a drawing

### S2 · The count

- Given: the options of S1
- When: the person ticks one new option
- Then: the foot reads "1 on the page today, 1 new chosen." and the buttons are "Cancel" and "Use the 2 chosen"; there is no "Add all"

### S3 · Unticking what the page has

- Given: the options of S2
- When: the person unticks the option that is on the page
- Then: the foot reads "0 on the page today, 1 new chosen." followed by the name of that option and "leaves the page."; the button reads "Use the 1 chosen"

### S4 · Use what was chosen

- Given: the option on the page ticked again and one new ticked
- When: the person presses "Use the 2 chosen"
- Then: the block is gone, the top of the analysis has two choices, the figures follow the new one when it is changed, and the version line reads "Version 2"

### S5 · Cancel

- Given: options waiting as in S1, in another conversation
- When: the person presses "Cancel"
- Then: the block is gone, the page has its one choice and the version line reads "Version 1"

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-offer-on-the-page` | M | `02-option-without-drawing/01` | An option says it is on the page; the answer names what stays, what is new and what leaves |
| `02-ui-foot-and-buttons` | M | `02-option-without-drawing/03` | The block's label, lines, foot and buttons for such a choice |
| `03-web-ticks-on-arrival` | M | 01, 02 | The web ticks what is on the page, on arrival, after a reload and after more options |
| `04-assistant-guidance` | S | 01 | What the Assistant is told about choices that are not charts |
