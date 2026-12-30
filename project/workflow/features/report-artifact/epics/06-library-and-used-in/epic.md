# Epic 06 · Library and Used in

Feature: `report-artifact` · Status: see `state.json`

## Goal

A report saved to the Library is a row of the Library beside the analyses, found by its name and filtered under Reports, and opens on its own at its address, where asking about it starts a conversation with the report on the right. An analysis that reports use says so on the line under its header, "Used in N reports", and the list behind it names each report as a link with the version of the analysis it uses.

## Why this is one testable unit

Both tickets are one walk in the web with two saved analyses and two reports: Library, the Reports filter, a report row, its page, then an analysis and its "Used in" list, whose links lead back to the reports. The data is made through the service routes, so no Assistant answer is needed to see rows and links.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-artifact up
```

Open: http://localhost:5974. Ready when: the Start page shows its composer.

## Scenarios

### S1 · A saved report is in the Library

- Given: a report made from a saved analysis and saved to the Library, and another report left as a draft
- When: the person opens the Library and types the report's name in the search
- Then: the saved report is a row with its name, the second line "Report · made by the Assistant, no playbook · version 1.1.0", Data, Owner and Updated; the draft is not listed; "Reports" in the filter is enabled and its count went up by one

### S2 · Open it and ask

- Given: S1
- When: they pick the report's name, then type a question in the composer and send it
- Then: the report shows alone on the right with its version line "Version 1.1.0" and no Save to Library button; sending lands them in a new conversation with the report still on the right

### S3 · Used in on an analysis

- Given: a saved analysis with two versions, a saved report that uses its newest version and a draft report that uses version 1
- When: they open the analysis from the Library and press "Used in 2 reports"
- Then: the list is titled "Used in 2 reports"; the first row is the saved report, "Report · version 1.0.0 · in the Library · uses version 2 of this analysis"; the second is the draft, "Report · version 1.0.0 · draft, not saved yet · uses version 1 of this analysis" with the tag "Earlier version"; Escape closes the list

### S4 · The links and the absent control

- Given: S3 and a second saved analysis that no report uses
- When: they follow each report's link, then open the second analysis
- Then: the saved report opens at its Library address and the draft in its conversation; the second analysis has no "Used in" control

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-library-report-rows` | M | `05-report-in-conversation/04-save-and-status-lines` | Saved reports are Library rows, the Reports filter works, a row opens the report alone and the first message starts a conversation about it |
| `02-used-in-control` | M | `05-report-in-conversation/01-row-and-panel`, `02-report-service/05-used-in-query` | "Used in N reports" beside the version control of an analysis, with the list of reports and their links |
