# Validation 02 · The "Used in" control

Feature: `report-artifact` · Epic: `06-library-and-used-in` · Ticket: `02-used-in-control`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200`.

## Preconditions

Every titration request carries `-H 'X-Organization-Id: northgate-health'`; requests with a body also `-H 'Content-Type: application/json'`. Assistant requests also carry `-H 'X-User-Id: maya'`.

- The Organization's data is shared with validators running at once: every name starts with `VALR62-` and rows are found by their exact names, never by totals.
- Reading the panel: the body of an analysis is drawn inside the panel's frame (`iframe` with `artifact-frame.html`), which the outer page cannot read. The line under the header and the "Used in" control are on the outer page. The outer page always carries a hidden "Nothing here yet." text in the panel: ignore it.
- Sending a message: fill the composer and press Enter once. Never click the send button afterwards: while the turn runs it is the Stop button and a click ends the turn as "Stopped".
- A real conversation: open `http://localhost:5974`, send `Reply with the single word ready.`, wait for the answer (up to 120 s) and read the conversation id from the address as K.
- Analysis U (used): `POST http://localhost:5962/analyses/pages` with `{"title":"VALR62-Used analysis","conversationId":"valr62-1","origin":{"kind":"assistant"}}` → 201, note `id` as U; `PUT http://localhost:5962/analyses/U/page` with `{"source":"export default function Page() { return <p>VALR62 version one</p>; }","change":"First draft"}` → 200; `PUT http://localhost:5962/analyses/U/library` → 201.
- Report D (draft, uses version 1): `POST http://localhost:5962/reports/pages` with `{"title":"VALR62-Draft report","conversationId":"K","analysisId":"U"}` → 201 with `analysis.version` 1 and `version` null; note `id` as D; `PUT http://localhost:5962/reports/pages/D/text` with `{"source":"VALR62 draft words.","change":"First text"}` → 200 with `version` "1.0.0".
- Then the second version of U: `PUT http://localhost:5962/analyses/U/page` with `{"source":"export default function Page() { return <p>VALR62 version two</p>; }","change":"Second draft"}` → 200; `GET http://localhost:5962/analyses/U` has `version` 2.
- Report S (saved, uses version 2): `POST http://localhost:5962/reports/pages` with `{"title":"VALR62-Saved report","conversationId":"valr62-2","analysisId":"U"}` → 201 with `analysis.version` 2; note `id` as S; `PUT http://localhost:5962/reports/pages/S/text` with `{"source":"VALR62 saved words.","change":"First text"}` → 200 with `version` "1.0.0"; `PUT http://localhost:5962/reports/pages/S/library` → 201.
- Analysis V (no report): the same three requests as U with title "VALR62-Unused analysis", conversationId "valr62-3" and source `VALR62 unused body`; note `id` as V.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `GET http://localhost:5962/analyses/U/used-in` and `GET http://localhost:5962/analyses/V/used-in` | U: 200, two entries, the first with `reportId` S, `inLibrary` true, `usesAnalysisVersion` 2, `isNewestAnalysisVersion` true, the second with `reportId` D, `inLibrary` false, `conversationId` K, `usesAnalysisVersion` 1, `isNewestAnalysisVersion` false. V: 200, an empty list |
| 2 | Open `http://localhost:5974/library/V` | The panel shows the title "VALR62-Unused analysis" and the line "Version 1"; nowhere on the page is there the text "Used in" |
| 3 | Open `http://localhost:5974/library/U` | The panel shows the title "VALR62-Used analysis" and the line "Version 2"; on that line, right after "Version 2" and before the note of the version, a button reads "Used in 2 reports" |
| 4 | Read the views of the panel | Exactly "Visual" and "Source"; no "History" |
| 5 | Press "Used in 2 reports" | A list opens under it with the title "Used in 2 reports" and exactly two rows. The button is marked expanded |
| 6 | Read row 1 | The report's name "VALR62-Saved report" as a link; under it exactly "Report · version 1.0.0 · in the Library · uses version 2 of this analysis"; no tag "Earlier version" |
| 7 | Read row 2 | The name "VALR62-Draft report" as a link; under it exactly "Report · version 1.0.0 · draft, not saved yet · uses version 1 of this analysis"; followed by the tag "Earlier version" |
| 8 | Read the two links | Row 1 leads to `/library/reports/S`; row 2 leads to `/conversations/K?report=D` |
| 9 | Press Escape | The list closes and the button is marked not expanded |
| 10 | Press "Used in 2 reports" again, then click on the panel's title "VALR62-Used analysis" (outside the list) | The list closes |
| 11 | Press Tab until the button "Used in 2 reports" has the focus, then press Enter | The list opens; pressing Tab moves the focus to the link "VALR62-Saved report", then to "VALR62-Draft report"; Escape closes the list |
| 12 | Open the list and follow the link "VALR62-Saved report" | The address ends `/library/reports/S`; the list is closed; the panel shows the report titled "VALR62-Saved report" with the line "Version 1.0.0" |
| 13 | Go back (browser Back), open the list and follow the link "VALR62-Draft report" | The address is `/conversations/K?report=D`; the panel shows the report titled "VALR62-Draft report"; the subtitle reads "Report · draft, not saved yet" followed by " · " and its origin |
| 14 | Open `http://localhost:5974/conversations/K?analysis=U` | The conversation K with the panel showing "VALR62-Used analysis" and the same "Used in 2 reports" control after "Version 2"; its list has the same two rows |
| 15 | Open `http://localhost:5974/conversations/K?analysis=V` | The panel shows "VALR62-Unused analysis" with no "Used in" text |
| 16 | In that conversation send `Turn the analysis "VALR62-Unused analysis" into a short report.` and wait up to 180 s without reloading or leaving the page | Without a reload, the line under the header of the panel showing "VALR62-Unused analysis" gains a button "Used in 1 report" after "Version 1". If the panel shows the report instead of the analysis, open `http://localhost:5974/conversations/K?analysis=V` once, which is a navigation, not a reload of a page that was already showing it, and expect "Used in 1 report" there; also `GET http://localhost:5962/analyses/V/used-in` has exactly one entry |
| 17 | Press "Used in 1 report" | A list titled "Used in 1 report" with exactly one row; its second line is exactly "Report · version V · draft, not saved yet · uses version 1 of this analysis", V being the `version` the service answers for that report (`GET /reports/pages/<id>`); no tag "Earlier version"; its link leads to `/conversations/K?report=<that report's id>` |
| 18 | In `/home/andres/Helios/titration/.claude/worktrees/report-artifact`: `pnpm --filter @titration/web test -- used-in` and `pnpm --filter @helios/ui test` | Exit 0, no failed test |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/reports/pages/D
curl -s -X POST -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -d '{"conversationIds":["K","valr62-2"]}' http://localhost:5962/reports/pages/delete-by-conversation
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/reports/pages/S
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/analyses/U
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/analyses/V
```

Then, in `http://localhost:5974/conversations`, select the conversation K and delete it (this removes its draft reports).
