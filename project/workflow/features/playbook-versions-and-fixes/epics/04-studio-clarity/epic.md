# Epic 04 · Studio clarity

Feature: `playbook-versions-and-fixes` · Status: see `state.json`

## Goal

The studio explains itself while a playbook is made. A new playbook shows what a playbook is and how one is made, as a drawn path that moves and three steps with an example each, until its first piece exists. The button `Add an analysis or a report` takes the person to the composer and offers two ways to start. A report piece draws its figures as its reader will see them. A draft says which version it will be, and each analysis piece says its own version in the strip and beside the preview line.

## Why this is one testable unit

It is one walk in the web through one new playbook: press `New playbook` on Playbooks, read the panel on the right, press Add, ask for an analysis and a report, and read the header, the strip and the report. Everything is seen on the page; nothing needs the code or a log.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-versions-and-fixes up
```

Open: `http://localhost:5774`. Ready when: the home page shows its composer.

## Scenarios

### S1 · A new playbook explains itself

- Given: the Playbooks page
- When: they press `New playbook`
- Then: the panel on the right shows `New playbook` and `How one is made`, the headline `What you know about a topic, ready for everyone to use`, a line with five stops (`You ask`, `It becomes a piece`, `You answer`, `You publish`, `Everyone asks`) that fills stop by stop in colour and starts again, and three numbered steps with an example each. `No pieces yet` is not shown. It looks right in light and in dark

### S2 · The first piece takes its place

- Given: the new playbook of S1
- When: they ask for an analysis and its turn ends
- Then: the path and the steps are gone; the strip shows the analysis and the panel shows its page

### S3 · Add helps

- Given: a draft with one analysis
- When: they press `Add an analysis or a report`
- Then: the cursor is in the composer, whose placeholder reads `Describe the analysis or the report to add`; the conversation shows `What should I add? Say it in your own words, or start from one of these.` and two buttons, one for an analysis and one for a report named after the analysis. Pressing one writes its text in the composer and sends nothing

### S4 · A report piece draws its figure

- Given: a draft with an analysis
- When: they ask for a report with a figure from the analysis and a section left for the author, and pick the report in the strip
- Then: the figure is drawn with the Organization's data and under it `From the analysis <name> · preview with Northgate Health data`; the section for the author is still a marked slot with `Left empty for the author.`

### S5 · A draft says its versions

- Given: a draft never published, with an analysis
- When: they look at the header, the strip and the line above the strip, then ask for a change to the analysis
- Then: the header reads `Playbook · draft, not published · will be version 1.0.0`; the piece reads `Analysis · version N` and the line `Version N · preview with Northgate Health data`; after the change both show the next number

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-new-playbook-path` | M | `01-design/01-fold-boards` | The empty studio shows the moving path and the three steps (a part of `@helios/ui` with a story); `No pieces yet` goes |
| `02-add-button` | S | `01-design/01-fold-boards` | Add focuses the composer, changes its placeholder and offers two ways to start that fill the composer without sending |
| `03-report-piece-figures` | S | `02-fixes/02-report-figure-block` | A report piece draws each figure with the report's own figure renderer and a source line; slots stay |
| `04-draft-versions` | S | `01-design/01-fold-boards` | Header `will be version 1.0.0`; `Analysis · version N` in the strip; `Version N · preview with <Organization> data` |

## Derived copy to raise as pending rows

Texts no board draws; each is marked "derived" in its ticket.

- The analysis suggestion of Add: the board draws a sample sentence about pending results; the product shows `Add an analysis` and writes `Add an analysis of ` in the composer (`02-add-button`).
- `Analysis · version N · does not run`, and plain `Analysis` for an analysis whose page is not written yet (`04-draft-versions`).
- The analysis name under a figure of a report piece opens that analysis as the piece shown (`03-report-piece-figures`).
