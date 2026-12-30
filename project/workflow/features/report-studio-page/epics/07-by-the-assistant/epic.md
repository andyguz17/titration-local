# Epic 07 · The same by asking the Assistant

Feature: `report-studio-page` · Status: see `state.json`

## Goal

With a report open beside the Conversation, the person asks in words for what the bar and the places for text do by hand: take a part out, put a part of the analysis back, move a block, write a text at a place. The Assistant does it through report tools that work by block, each request is the report's next version with the Assistant's sentence of what changed, and the Conversation shows the line that names that version. The Assistant is also told what the studio is (the page as it prints, pointing at a block to move it or take it out, the places for text), so it can explain it in its own words.

## Why this is one testable unit

The entry point is the composer of a Conversation with a report open. The outputs are visible from outside: the page of the report on the right, the version button of the report, the line "Version N of the report" in the Conversation, and the report as the titration API returns it (`blocks`, `version`, the `change` of its versions). Nothing of the Assistant's wording is checked.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-studio-page up
```

Open: http://localhost:5974. Ready when: the web answers 200 and `http://localhost:3800/health` answers 200. The Assistant needs a working Anthropic key: the first thing to do is one real turn ("Hello") and see that it answers; a rejected key is a problem of the environment, not of the epic.

The scenarios need a report: in a new Conversation ask the Assistant for an analysis with a chart, a table and numbers, press Save to Library, then Create report.

## Scenarios

### S1 · Take a part out by asking

- Given: a report just created, open on the right, at version 1.0.0, with the places "Write an opening here, or ask the Assistant to write it" and "Write what you want the committee to decide" and two or more parts of the analysis between them
- When: the person writes in the composer a request to take one part out, naming it by its title
- Then: the part is no longer on the page; the Conversation shows the line "Version 1.1.0 of the report"; the version button of the report shows 1.1.0 with a short sentence by the Assistant; the analysis still has the part

### S2 · Put it back by asking

- Given: S1 done
- When: the person asks to put that part back in the report
- Then: the part is on the page again, the Conversation shows "Version 1.2.0 of the report", and the report holds that part once

### S3 · Move by asking

- Given: a report with two or more parts
- When: the person asks to move the first part so that it is the last one before "For decision"
- Then: the part is the last block before the place "Write what you want the committee to decide", every other block keeps its order, and the report has its next version, named by a line in the Conversation

### S4 · Write at a place by asking

- Given: the place "Write an opening here, or ask the Assistant to write it" still a dashed line
- When: the person asks the Assistant to write the opening
- Then: the dashed line is gone and a text stands in its place as plain text of the page, with no border and no tag "Typed by you"; the report has its next version, named by a line in the Conversation

### S5 · Ask what the studio is

- Given: a report open, at any version
- When: the person asks what they can do on this page
- Then: the Assistant answers in its own words; the report keeps its version and no "Version N of the report" line is added

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-report-block-tools` | M | `03-report-content-blocks/03-endpoints` | The report tools of the MCP server work by block: move, take out, put a part in, write a text; each a version by the Assistant, named by a line in the Conversation |
| `02-studio-context-and-skill` | S | `07-by-the-assistant/01-report-block-tools` | The turn context and the report skills tell the Assistant what the studio is and how to change a report by blocks |
