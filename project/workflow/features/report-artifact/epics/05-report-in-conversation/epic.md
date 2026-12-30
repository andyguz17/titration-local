# Epic 05 · The report in the conversation

Feature: `report-artifact` · Status: see `state.json`

## Goal

A report the Assistant drafted opens on the right of its Conversation as a page of paper with its header, its version line, its Source and its Save to Library, and the person can change it by asking, read an earlier version, and see it being drafted or changed. It is the analysis panel's behaviour, part by part, for the new report.

## Why this is one testable unit

It is one walk in the web, with a report and a Conversation made through the API or by asking the Assistant: open the row or the address, read the page, pick versions, read Source, save, ask for a change.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-artifact up
```

Open: `http://localhost:5974`. Ready when: the home page shows its composer.

## Scenarios

### S1 · Open the report

- Given: a Conversation where the Assistant turned a saved analysis into a report
- When: they press the report row under the answer, or open the address with `?report=<id>`
- Then: the page of paper shows on the right with its title, who prepared it, the sections, the numbers as underlined links, the figure, the section still to be written and the Sources line; the row reads `Report · open on the right`; pressing a number opens the analysis on the version the report uses, and the report row brings the report back

### S2 · Versions

- Given: a report with two versions
- When: they open the version control and pick the first version, then press Back to the newest
- Then: the line under the header reads `Version 1.1.0` with the list (newest first, `Latest`, time, what changed); the earlier one shows tinted as `Version 1.0.0 of 2` with its own text and `Back to version 1.1.0`

### S3 · Source

- Given: the report open
- When: they press Source, then Visual
- Then: the text shows with line numbers and its references visible, and cannot be typed into; Visual brings the page back

### S4 · Save

- Given: a report that is a draft
- When: they press Save to Library once
- Then: the Conversation says `Saved to the Library`, the subtitle says `in the Library`, the button goes and no new version appears; if saving does not work, the line `It could not be saved to the Library. Its versions are still here; save again.` shows and the button stays

### S5 · Ask for a change

- Given: the report open, also on an earlier version
- When: they ask the Assistant to shorten the summary
- Then: while it works the row reads `Report · open on the right · updating` and the page stays; then the new version shows, the Conversation says `Version <the next one>` (with `made from version <the earlier one>` when asked from an earlier version), and a Conversation started from the Library follows the same way

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-row-and-panel` | M | `03-assistant-reports/01-report-tools`, `04-page-pieces/03-embedded-figure` | The row under the answer, `?report=` opens the panel, header, subtitle, the page of paper, linked numbers, the deleted-analysis form |
| `02-version-line` | M | `05-report-in-conversation/01-row-and-panel` | Data date and version control with its list, an earlier version, a change asked for from it, the Conversation's version lines, following new versions |
| `03-source-view` | S | `05-report-in-conversation/01-row-and-panel` | Source: the text, read only, with line numbers, for any version |
| `04-save-and-status-lines` | S | `05-report-in-conversation/02-version-line` | Save to Library once, its line and subtitle, no version added, the failed-save line |
| `05-working-states` | S | `05-report-in-conversation/01-row-and-panel` | Being made, Updating, Not finished, waiting bars, the `updating` word on the row, loading forms |
