# Epic 03 · Adding the chosen options

Feature: `preview-eye-travel` · Status: see `state.json`

## Goal

When a person adds the options they chose, something always says it is being done, the options travel to their place, and the page ends on them (issue #778).

## Why this is one testable unit

A person ticks options, presses the button and watches until the new version is there.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py preview-eye-travel up
```

Open: http://localhost:5274. Ready when: the Start page shows the composer. The Assistant needs its key (`.claude/workflow/README.md`).

## Scenarios

### S1 · Add the chosen

- Given: an analysis, scrolled to its top, and a box of options (send "Show me other ways to show that, as options to choose from")
- When: you tick two and press "Add the 2 chosen"
- Then: the box is busy, the page goes to the place, the two options travel into a frame "Being added to the analysis", the conversation says "Adding the 2 chosen to the analysis", and at the end the border folds into the rule with "New in version N"

### S2 · You moved the page

- Given: another box of options
- When: you press "Add all N" and then scroll the page yourself
- Then: the page stays where you left it; the marks and the count are there

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-sign-of-work` | M | none | The busy box and the work line, with no gap |
| `02-page-goes-to-them` | M | `03-adding-the-chosen/01-sign-of-work` | The page goes to the place and ends on the parts |
| `03-options-travel` | L | `02-the-movement/03-border-folds`, `03-adding-the-chosen/02-page-goes-to-them` | The options travel, the frame waits and folds |
