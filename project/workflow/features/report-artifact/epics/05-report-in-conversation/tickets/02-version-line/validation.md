# Validation 02 · The version line

Feature: `report-artifact` · Epic: `05-report-in-conversation` · Ticket: `02-version-line`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200`.

## Preconditions

Every titration request carries `-H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json'`; assistant requests carry `-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya'`. Shell variables below are set in one shell session: `T=http://localhost:5962`, `W=http://localhost:5974`, `D=$(mktemp -d)`.

- Conversation K (a real one, the page needs it): open `http://localhost:5974`, send `Reply with the single word ready.`, wait for the answer (up to 120 s), read K from the address `/conversations/K`. Send with Enter once; never click the send button afterwards (while a turn runs it is Stop).
- Saved analysis A, with a calculation of literal rows and a page of two blocks ("poll" means repeat every second, at most 60 times, until no status is `queued` or `running`):
  1. `curl -s -X POST $T/analyses/pages -d '{"title":"VALR2 Source","conversationId":"K","origin":{"kind":"assistant"}}'` -> 201, note `id` as A.
  2. `curl -s -X PUT $T/analyses/A/calculations/pending_totals -d '{"language":"sql","code":"select 18.6 as rate, 2134 as n, 1 as k union all select 19.9, 11482, 2 order by k","parameters":[],"reads":[]}'` -> 200.
  3. `curl -s -X POST $T/analyses/A/calculations/pending_totals/results -d '{"parameters":{}}'`; note `id` as `Q`; poll `curl -s "$T/analyses/A/calculation-results?ids=Q"` until `status` is `ok`.
  4. `curl -s -X PUT $T/analyses/A/page -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALR2 Source\"><Stat label=\"Total\" value=\"42\" /><Stat label=\"Second\" value=\"7\" /></AnalysisPage>;\n}\n","change":"First draft"}'` -> 200.
  5. `curl -s -X PUT $T/analyses/A/library` -> 201 (saved to the Library).
  6. `curl -s $T/analyses/A` -> note `version` as AV; `curl -s $T/analyses/A/versions/AV` -> note `differs[0].fingerprint` as FP (the identity of the first block of the page).
- Report R: `curl -s -X POST $T/reports/pages -d '{"title":"VALR2 Report","conversationId":"K","analysisId":"A"}'` → 201, note `id` as R (its `version` is null: nothing is written yet).
- Report text T1: write this to `$D/t1.md`, with FP replaced:
  ```
  # VALR2 Briefing

  ## Summary
  The rate was {{pending_totals.rate}} and the count {{pending_totals.n#2}}.

  ## Findings
  ::figure FP · title "VALR2 Rate card"

  ## For discussion
  ::to-write "VALR2 points still to be written."
  ```
  Then `curl -s -X PUT $T/reports/pages/R/text -d "$(python3 -c 'import json;print(json.dumps({"source":open("'$D'/t1.md").read(),"change":"First text"}))')"` → 200; the answered `version` is `1.0.0` (note it as V1).
- Second version: the same with `$D/t2.md` (T1 with the Summary line changed to `A shorter summary: {{pending_totals.rate}}.`) and change `Shorter summary` → 200; the answered `version` is `1.1.0` (note it as V2). The steps compare the page with the service's own answers.
- Reading the page: the page of paper is plain page content; the figure is inside a frame (ignore it in these steps). The list of versions opens when the control `Version <V2>` is pressed.
- Sending a message: fill the composer and press Enter once. Never click the send button afterwards: while the turn runs it is Stop.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `GET $T/reports/pages/R/versions` and `GET $T/analyses/A` (note the `dataAsOf` the report's `analysis` carries in `GET $T/reports/pages/R` as DA) | 200 both; the versions list has at least two entries; the newest is V2, the one before V1; note each entry's change text as C2 and C1 |
| 2 | Open `http://localhost:5974/conversations/K?report=R` | Under the header (title `VALR2 Report`) a line holds the control `Version V2` (the dotted label, exactly as the service answered), C2 and a time; at its right `Data as of` followed by a date and a time when DA is not null (the date is DA's date in the Organization's time zone), no `Data as of` text when DA is null |
| 3 | Press the control `Version V2` | A list opens with exactly two rows, newest first: `Version V2` with the tag `Latest` and C2, then `Version V1` with C1; each row has a time |
| 4 | Press the row `Version V1` | The list closes; the address holds `version=V1`; the line is tinted and reads `Version V1 of 2` and C1, with a link or button `Back to version V2`; the page shows the Summary sentence of T1 (`The rate was`), not `A shorter summary:` |
| 5 | Reload the page | The address still holds `version=V1`; the same earlier-version line and text show |
| 6 | Press `Back to version V2` | The address has no `version`; the control reads `Version V2`; the page shows `A shorter summary:` |
| 7 | Open `http://localhost:5974/conversations/K?report=R&version=9.9.9` | The control reads `Version V2` (the newest) and the page shows `A shorter summary:`; no error text |
| 8 | Open `http://localhost:5974/conversations/K?report=R&version=V1`, then in the composer send (Enter once) exactly: `Change the summary sentence to one short sentence.` and wait up to 180 s until the send button is no longer Stop | The turn is answered; the address no longer has `version`; the control reads a version newer than V2 (note it as V3; `GET $T/reports/pages/R` answers `version` V3); the page's Summary is not the text of V1; under the answer a Conversation line reads `Version V3, made from version V1` |
| 9 | Press the control and read the list | Three rows, newest first: `Version V3` with `Latest`, `Version V2`, `Version V1`; only the first carries the tag |
| 10 | Open `http://localhost:5974/conversations/K?report=R&version=V1` and in the composer send (Enter once) exactly: `What is the Summary section of this report about? Answer in one sentence.` Wait up to 180 s | The turn is answered; the address still holds `version=V1`; `GET $T/reports/pages/R` still answers `version` V3 (no version made); the request body of that turn's `POST` to `/conversations/K/turns` has the context item `{"kind":"report","id":"R","label":"VALR2 Report","version":{"open":1,"newest":3}}` |
| 11 | Save the report and make a second Conversation: `curl -s -X PUT $T/reports/pages/R/library` -> 201; open `http://localhost:5974`, send (Enter once) `Reply with the single word ready.`, read its id K2 from the address; open `http://localhost:5974/conversations/K2?report=R` and in its composer send (Enter once) exactly: `Add a short closing paragraph to this report.` Wait up to 180 s | The panel `Report` is open beside K2 with R's title; after the answer the control reads a version newer than V3 without reloading the page, `GET $T/reports/pages/R` agrees, and K2 shows the line `Version <that version>`; K, which made the report, shows no line for it |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/reports/pages/R
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/analyses/A
```

Then, in `http://localhost:5974/conversations`, select the conversation K and delete it (the unsaved report is removed with it).

Then delete the conversation K2 the same way.
