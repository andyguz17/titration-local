# Epic 04 · The pieces of the page

Feature: `report-artifact` · Status: see `state.json`

## Goal

`@helios/ui` and the page frame can draw what a report is made of: the page of paper inside the panel, a number that links to its analysis, a section still to be written, the Sources line, and a figure that is one piece of an analysis page shown alone, with the line that says where it came from. After this epic a person who opens a report sees the piece of the analysis by itself, at the size its content needs, never the whole page.

## Why this is one testable unit

A person opens `/conversations/<id>?report=<id>` for a report whose text has a figure and looks at what is drawn: the figure shows one block of the analysis page and nothing else of it, the line under it names the analysis, its version and the data date, the numbers are underlined links, the empty section is a dashed slot and the page ends with a Sources line. The three tickets build on one another and are checked together in that one page; the library parts also have offline checks.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-artifact up
```

Open: http://localhost:5974. The offline checks of `02-paper-number-slot` need no server: `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui check`, and `pnpm --filter @titration/web test` for the frame.

## Scenarios

### S1 · One piece, alone

- Given: a report whose text has a figure of one block of an analysis page that has two blocks
- When: the person opens the report
- Then: the figure shows the text and values of that block only; the other block's text is nowhere on the page; there is no scrollbar inside the figure

### S2 · Where the figure comes from

- Given: S1
- When: the person reads under the figure and then switches between the light and dark themes
- Then: the line reads "From the analysis <name>, version N · data as of <date>" with the name as a link, the caption sits above the figure, and the figure stays readable in both themes

### S3 · Numbers, the empty section and the sources

- Given: a report whose text has linked numbers, a section marked still to be written and a Sources line
- When: the person reads the page
- Then: each number is underlined and hovering it says "From <analysis>, version N"; the empty section is a dashed muted slot with its text; the page ends with a Sources line naming the analysis, its version and the data date

### S4 · The analysis was deleted

- Given: a report whose analysis was deleted
- When: the person opens it
- Then: each number says "source deleted", the figure says "The analysis this figure came from was deleted." with the line "From the analysis <name>, version N · deleted", and the Sources line says the analysis was deleted

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-frame-single-piece` | M | `01-design-to-repo/01-fold-proposal-boards` | The page frame shows one block of an analysis page alone, from kept results, and reports its height |
| `02-paper-number-slot` | M | `01-design-to-repo/01-fold-proposal-boards` | The page of paper, the linked number, the section still to be written and the Sources line in `@helios/ui` |
| `03-embedded-figure` | M | `04-page-pieces/01-frame-single-piece`, `04-page-pieces/02-paper-number-slot` | The figure of a report: caption, slot, the line under it, its deleted form, and the part that puts the single-piece frame inside it |
