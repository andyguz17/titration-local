# Epic 03 · The page shows a view that is not available

Feature: `hfs-upgrade-and-view-failures` · Status: see `state.json`

## Goal

In the Data segment of an analysis and in New analysis › Start from the data, a view that cannot be read keeps its place with a warning mark and "Not available right now". Selected, it says why and offers Try again; it cannot be picked for a new analysis. The other views look and work as before.

## Why this is one testable unit

Two pages in the browser, with one broken view published on the stack's HFS beforehand and removed afterwards. Everything checked is text and controls on the page.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py hfs-upgrade-and-view-failures up
```

Open: http://localhost:5274. Ready when: the Analyses page lists "Tests Pending at Discharge".

Publish the broken view first (the command is in `epics/02-views-survive-a-broken-view/epic.md`, Start).

## Scenarios

### S1 · The Data list keeps the view

- Given: `broken_view` is published; http://localhost:5274/analyses/tests-pending-at-discharge/editor is open.
- When: the person chooses Data in the list's segmented control.
- Then: eight views. `broken_view` shows a warning mark and "Not available right now"; the other seven show what they hold and their size, as before. Nothing says "Views are not available right now."

### S2 · The view selected

- Given: S1.
- When: the person selects `broken_view`.
- Then: the detail shows the band "This view is not available right now. Its rows and figures cannot be shown. The other views are not affected." with Try again; Query this view is disabled; Columns lists `c`; "For your parameters" and "Sample rows" each say "Not shown while the view is not available."

### S3 · Try again after the view is fixed

- Given: S2, then `broken_view` is removed from HFS.
- When: the person presses Try again.
- Then: the list shows seven views, none marked, and no band.

### S4 · Start from the data

- Given: `broken_view` is published again; http://localhost:5274/analyses/new is open with Start from the data chosen.
- When: the person tries to pick `broken_view`, then picks `encounters`.
- Then: `broken_view` is listed with the warning mark and "Not available right now" and does not get picked; the label reads "1 of 8 views chosen"; the note ends with "A view that is not available right now cannot be picked."

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-data-segment` | M | `02-views-survive-a-broken-view/01-list-views-availability` | The Data list row and the view's detail |
| `02-start-from-the-data` | S | `03-web-view-not-available/01-data-segment` | The picker row that cannot be picked, the note, unpicking |
