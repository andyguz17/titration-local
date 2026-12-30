# Validation 01 · Library report rows

Feature: `report-artifact` · Epic: `06-library-and-used-in` · Ticket: `01-library-report-rows`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200`.

## Preconditions

Every titration request carries `-H 'X-Organization-Id: northgate-health'`; requests with a body also `-H 'Content-Type: application/json'`. Assistant requests also carry `-H 'X-User-Id: maya'`.

- The Organization's data is shared with validators running at once: every name below starts with `VALR61-`, rows are found by searching that prefix, and totals are read from the page before and after, never assumed.
- Reading the panel: the body of an analysis or report is drawn inside the panel's frame (`iframe` with `artifact-frame.html`), which the outer page cannot read. Read it through the frame (`page.frameLocator('iframe')` or `page.frames()`), waiting up to 15 s. The outer page always carries a hidden "Nothing here yet." text in the panel: ignore it.
- Sending a message: fill the composer and press Enter once. Never click the send button afterwards: while the turn runs it is the Stop button and a click ends the turn as "Stopped".
- Filter counts follow the search, so they are read with the search empty.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5974/library` with the search empty and read the filters | "All", "Analyses" and "Reports" each carry a number and "Reports" is enabled (not greyed, pickable). Note the three numbers as N0, A0, P0 |
| 2 | Create the analysis: `POST http://localhost:5962/analyses/pages` with `{"title":"VALR61-Analysis","conversationId":"valr61-1","origin":{"kind":"assistant"}}` → 201, note `id` as A; `PUT http://localhost:5962/analyses/A/page` with `{"source":"export default function Page() { return <p>VALR61 analysis body</p>; }","change":"First draft"}` → 200; `PUT http://localhost:5962/analyses/A/library` → 201 | Statuses as written |
| 3 | Create the saved report: `POST http://localhost:5962/reports/pages` with `{"title":"VALR61-Quarterly report","conversationId":"valr61-1","analysisId":"A"}` → 201 with `version` null, note `id` as R; `PUT http://localhost:5962/reports/pages/R/text` with `{"source":"# VALR61-Quarterly\n\nFirst.","change":"First draft"}` → 200 with version "1.0.0"; then the same route with `{"source":"# VALR61-Quarterly report\n\nVALR61 report body.","change":"Second text"}` → 200 with version "1.1.0"; `PUT http://localhost:5962/reports/pages/R/library` → 201 or 200 | Statuses as written |
| 4 | Create the draft report: `POST http://localhost:5962/reports/pages` with `{"title":"VALR61-Draft report","conversationId":"valr61-2","analysisId":"A"}` → 201, note `id` as D. Leave it unsaved | 201 |
| 5 | Reload `http://localhost:5974/library` and read the filters with the search empty | "All" is N0 + 2, "Analyses" is A0 + 1, "Reports" is P0 + 1 |
| 6 | Type `valr61-` in the search and wait 2 s | Exactly two rows, in this order: "VALR61-Quarterly report", "VALR61-Analysis". "VALR61-Draft report" is not listed. "All" shows 2, "Analyses" 1, "Reports" 1 |
| 7 | Read the column headers | Exactly Name, Data, Owner, Updated; nothing reads "Status" |
| 8 | Read the row "VALR61-Quarterly report" | Second line is exactly "Report · made by the Assistant, no playbook · version 1.1.0"; Data is a dash; Owner "Maya Okafor"; Updated starts with "Today"; the icon at the left of the name differs from the icon of the row "VALR61-Analysis" |
| 9 | Read the row "VALR61-Analysis" | Second line "Analysis · made by the Assistant, no playbook · version 1"; Data is a dash |
| 10 | Pick "Reports" with the search kept | Exactly one row, "VALR61-Quarterly report" |
| 11 | Pick "Analyses" | Exactly one row, "VALR61-Analysis" |
| 12 | Pick "All", then type `quarterly report` in the search and wait 2 s | Only the row "VALR61-Quarterly report" shows among the rows whose name starts with VALR61 (the typed words are highlighted in the name) |
| 13 | Type `valr61-zzzz` in the search and wait 2 s | No table rows; the texts "Nothing in the Library matches this search" and "Nothing saved has “valr61-zzzz” in its name, its playbook or its owner."; a button "Clear search"; "Reports" is still enabled |
| 14 | Press "Clear search", type `valr61-` and wait 2 s, then read the link of the name "VALR61-Quarterly report" | It leads to `/library/reports/R` |
| 15 | Pick the name "VALR61-Quarterly report" | The address ends `/library/reports/R`. The panel on the right shows the title "VALR61-Quarterly report", the subtitle "Report · in the Library · made by the Assistant, no playbook", the views "Visual" and "Source", the line "Version 1.1.0", and the text "VALR61 report body." |
| 16 | Look for the button "Save to Library" | There is none anywhere on the page |
| 17 | Read the left side | The heading "Ask about this report"; the line "Or say what to change. The page on the right updates as it is made."; a composer; no suggestions and no error text (the report was made in no turn) |
| 18 | Look at the menu and the top bar | The menu is a rail (icons only, no "Recent" list); the top bar shows "VALR61-Quarterly report" |
| 19 | Open `http://localhost:5974/conversations` | No conversation was created by steps 15 to 18 (no new conversation named about VALR61) |
| 20 | Open `http://localhost:5974/library/reports/D` (the draft) and `http://localhost:5974/library/reports/valr61-no-such-id` | Each shows the panel's not-found state: no "VALR61-Draft report" title anywhere; "Ask about this report" still on the left |
| 21 | Open `http://localhost:5974/library/reports/R`, type `What is the title of this report?` in the composer and send | Within 10 s the address is `/conversations/<an id>?report=R` (note the id as K); the question shows as the first turn; the panel still shows "VALR61-Quarterly report" and "Version 1.1.0"; the request body of the `POST` to `/conversations/K/turns` has the context item `{"kind":"report","id":"R","label":"VALR61-Quarterly report","version":{"open":2,"newest":2}}` |
| 22 | Wait for the answer (up to 180 s) | An answer arrives whose text contains "Quarterly" |
| 23 | In that conversation send `Change the report so its body paragraph reads VALR61 changed body.` and wait up to 180 s without reloading or leaving the page | The panel's line becomes "Version 1.2.0" and the panel shows the text "VALR61 changed body"; `GET http://localhost:5962/reports/pages/R` has `version` "1.2.0" |
| 24 | Open `http://localhost:5974/library`, type `valr61-` in the search and wait 2 s | "VALR61-Quarterly report" is the first row with the second line "Report · made by the Assistant, no playbook · version 1.2.0" and Updated starting with "Today" |
| 25 | In `/home/andres/Helios/titration/.claude/worktrees/report-artifact`: `pnpm --filter @titration/web test -- library` | Exit 0, no failed test (these cover the playbook wording "Report · from the playbook <name> · version <version>", an "As of <date>" Data cell, and the loading and error states) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
curl -s -X POST -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -d '{"conversationIds":["valr61-1","valr61-2"]}' http://localhost:5962/reports/pages/delete-by-conversation
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/reports/pages/R
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/analyses/A
```

Then, in `http://localhost:5974/conversations`, select the conversation K and delete it.
