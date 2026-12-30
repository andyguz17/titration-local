# Epic 04 · Studio frame

Feature: `report-studio-page` · Status: see `state.json`

## Goal

A report open beside the conversation looks like the report studio of boards R2 and R3: the top bar shows the label "Report studio" after the conversation's title, the page of paper is 760 px wide at most and centred in its panel, the application keeps the height of the screen while the report's panel scrolls inside, and the composer says what can be asked of a report.

## Why this is one testable unit

A person opens a report in the browser and looks: the label in the top bar, the width of the page, what moves when they scroll, the two lines of the composer. Nothing needs the code; the report is made through the product.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-studio-page up
```

Open: `http://localhost:5974`. Ready when: the Start page shows its composer. Then, in a new conversation, ask the Assistant for an analysis with a chart, a table and numbers, press Save to Library, then Create report: the report opens on the right.

## Scenarios

### S1 · The label

- Given: a report open on the right
- When: the person reads the top bar
- Then: the conversation's title is followed, on the same line, by the label "Report studio": small bold text on a dark fill with 4 px corners

### S2 · The label goes with the report

- Given: the report open
- When: the person presses Close, or Back to the analysis
- Then: the top bar shows the conversation's title alone; opening the report again from its row in the conversation brings the label back

### S3 · The page is centred

- Given: the report open in a window 1440 px wide
- When: the person looks at the page of paper
- Then: it is 760 px wide at most, with the same space on its left and on its right inside the panel, and nothing beside it

### S4 · The page scrolls inside

- Given: the report open in a window 900 px high, the report longer than the panel
- When: the person scrolls the page of paper
- Then: only the page moves, with a thin scrollbar; the top bar, the report's header, the version line, the conversation and the composer stay where they are, and the window itself has no scrollbar

### S5 · The composer's lines

- Given: the report open and no turn running
- When: the person reads the composer
- Then: its placeholder is "Say what the report should say, or what to add from the analysis" and under it the one line "A report is made from one analysis. It changes only what the report shows, never the analysis.", nothing else; with the report closed, neither text shows

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-studio-label` | S | none | The studio label in `packages/ui` and "Report studio" in the top bar while a report is open |
| `02-page-width-and-scroll` | M | none | The page 760 px at most and centred; the panel scrolls inside, the application keeps the screen's height |
| `03-composer-lines` | S | none | The composer's placeholder and the line under it while a report is open |
