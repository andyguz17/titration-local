# Epic 06 · The block under the pointer

Feature: `report-studio-page` · Status: see `state.json`

## Goal

A person with a report open points at a chart, a table, a row of numbers or a text of the page and gets a thin accent outline around it and a small bar above its top right corner: where the block comes from, and three buttons, Move up, Move down and Take out of the report. Each press is the report's next version at once, and the version button says what was done: "Moved · <title>" or "Removed · <title>". The controls are off where they cannot apply: at the ends of the page, on an earlier version, and while the Assistant is changing the report.

## Why this is one testable unit

It is one walk on the report page with a report made through the product: point at a block, read the bar, press a button, read the page and the version button. The report's address in the service confirms the order of the blocks and the count of versions.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-studio-page up
```

Open: `http://localhost:5974`. Ready when: the home page shows its composer.

## Scenarios

### S1 · Point at a block

- Given: a report open on its newest version, with at least two parts of the analysis
- When: the person points at a chart
- Then: the chart has a 1 px accent outline and, above its top right corner, a bar on one line reading `From the analysis` followed by three icon buttons whose tooltips are `Move up`, `Move down` and `Take out of the report`; no other block shows an outline or a bar; with the pointer away from every block the page shows neither

### S2 · The bar on a text

- Given: a text typed by the person and a text written by the Assistant on the page
- When: the person points at each
- Then: on the typed text the bar holds the three buttons and no label (the tag `Typed by you` stays); on the Assistant's text the bar reads `Written by the Assistant` and the three buttons; a place for text never shows a bar

### S3 · Move

- Given: the bar of a block that is neither first nor last
- When: the person presses `Move up`
- Then: the block changes place with the one above it and nothing else on the page changes; the report has exactly one more version; the version button shows it with `Moved · <title of the block>`; the conversation gains no line

### S4 · Take out

- Given: the bar of a chart
- When: the person presses `Take out of the report`
- Then: the chart is no longer on the page; the report has exactly one more version, shown as `Removed · <title of the chart>`; the analysis, opened from the Source line, still shows the chart

### S5 · The ends of the page

- Given: the first block of the page and the last one
- When: the person points at each
- Then: on the first, `Move up` is shown off and pressing it does nothing; on the last, `Move down` is shown off; neither press makes a version

### S6 · Where the controls are off

- Given: an earlier version of the report open, or the Assistant changing the report
- When: the person points at a block or clicks a place for text
- Then: on the earlier version no bar shows and no place or text opens for typing; while the Assistant works the bar's buttons are off and the places and texts do not open; when the Assistant is done they work again

### S7 · Take out a text that sits at a place

- Given: a text typed at the place "Opening", or written by the Assistant at the place "For decision"
- When: the person presses `Take out of the report` on it
- Then: the text is gone and the dashed line of that place is back where the text was, with its sentence; the report has exactly one more version, shown as `Removed · <title of the text>`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-block-bar-component` | M | none | In `packages/ui`: the block of a page with its outline and its bar (label, Move up, Move down, Take out of the report) under the pointer or the keyboard focus; stories and tests |
| `02-move-and-take-out` | M | `06-block-under-pointer/01-block-bar-component`, `03-report-content-blocks/03-endpoints` | The bar wired on parts and texts; one version per press; `Moved · <title>` and `Removed · <title>` composed in the web; off at the ends |
| `03-controls-off` | S | `06-block-under-pointer/02-move-and-take-out`, `05-places-and-typing/02-typing-in-the-page` | No bar and no typing on an earlier version; buttons and places off while the Assistant changes the report; no Take out on a place for text |
