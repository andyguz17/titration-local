# Validation 05 · The working states

Feature: `report-artifact` · Epic: `05-report-in-conversation` · Ticket: `05-working-states`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200`; the Assistant answers `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' http://localhost:3800/conversations/K`.

## Preconditions

Every titration request carries `-H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json'`; assistant requests carry `-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya'`. Shell variables below are set in one shell session: `T=http://localhost:5962`, `W=http://localhost:5974`, `D=$(mktemp -d)`.

- Conversation K (a real one, the page needs it): open `http://localhost:5974`, send `Reply with the single word ready.`, wait for the answer (up to 120 s), read K from the address `/conversations/K`. Send with Enter once; never click the send button afterwards (while a turn runs it is Stop).
- Saved analysis A, with a calculation of literal rows and a page of two blocks ("poll" means repeat every second, at most 60 times, until no status is `queued` or `running`):
  1. `curl -s -X POST $T/analyses/pages -d '{"title":"VALR5 Source","conversationId":"K","origin":{"kind":"assistant"}}'` -> 201, note `id` as A.
  2. `curl -s -X PUT $T/analyses/A/calculations/pending_totals -d '{"language":"sql","code":"select 18.6 as rate, 2134 as n, 1 as k union all select 19.9, 11482, 2 order by k","parameters":[],"reads":[]}'` -> 200.
  3. `curl -s -X POST $T/analyses/A/calculations/pending_totals/results -d '{"parameters":{}}'`; note `id` as `Q`; poll `curl -s "$T/analyses/A/calculation-results?ids=Q"` until `status` is `ok`.
  4. `curl -s -X PUT $T/analyses/A/page -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALR5 Source\"><Stat label=\"Total\" value=\"42\" /><Stat label=\"Second\" value=\"7\" /></AnalysisPage>;\n}\n","change":"First draft"}'` -> 200.
  5. `curl -s -X PUT $T/analyses/A/library` -> 201 (saved to the Library).
  6. `curl -s $T/analyses/A` -> note `version` as AV; `curl -s $T/analyses/A/versions/AV` -> note `differs[0].fingerprint` as FP (the identity of the first block of the page).
- Report R: `curl -s -X POST $T/reports/pages -d '{"title":"VALR5 Report","conversationId":"K","analysisId":"A"}'` → 201, note `id` as R (its `version` is null: nothing is written yet).
- Report text T1: write this to `$D/t1.md`, with FP replaced:
  ```
  # VALR5 Briefing

  ## Summary
  The rate was {{pending_totals.rate}} and the count {{pending_totals.n#2}}.

  ## Findings
  ::figure FP · title "VALR5 Rate card"

  ## For discussion
  ::to-write "VALR5 points still to be written."
  ```
  Then `curl -s -X PUT $T/reports/pages/R/text -d "$(python3 -c 'import json;print(json.dumps({"source":open("'$D'/t1.md").read(),"change":"First text"}))')"` → 200; the answered `version` is `1.0.0` (note it as V1).
- Second version: the same with `$D/t2.md` (T1 with the Summary line changed to `A shorter summary: {{pending_totals.rate}}.`) and change `Shorter summary` → 200; the answered `version` is `1.1.0` (note it as V2). The steps compare the page with the service's own answers.
- Observing a running turn: after sending, poll the page every second for up to 180 s (`browser_evaluate` once per poll) and record the texts of the report row and the panel header while the composer's button is Stop (its accessible name is `Stop`); this is the only way the states are seen, and a state is expected only if the turn ran longer than 5 s. A turn that ended before the first poll leaves nothing to check; repeat the message once in that case.
- Loading is provoked with `browser_run_code_unsafe`: `page.route('**/reports/pages/R', async route => { await new Promise(r => setTimeout(r, 4000)); await route.continue(); })`, removed with `page.unroute` afterwards.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5974/conversations/K?report=R` with every `GET **/reports/pages/R` delayed 4 s (intercepted) | While it waits, the panel shows the Close-only header and the text `Loading the report`; afterwards the title `VALR5 Report` and the page |
| 2 | Remove the interception. Open `http://localhost:5974/conversations/K?report=R&version=V1` with every `GET **/reports/pages/R/versions/V1` delayed 4 s (intercepted) | While it waits the text `Loading the version` shows; afterwards the earlier-version line (`Version V1 of 2`) and the V1 text; remove the interception |
| 3 | Open `http://localhost:5974/conversations/K` (the analysis `VALR5 Source` was made in it) and send (Enter once) exactly: `Make a report from the analysis VALR5 Source for the committee: a summary with its numbers, a findings section with the first figure, and a section to write later.` While the turn runs, poll as in the preconditions | While the composer shows Stop: the panel `Report` opens by itself within the turn; the status text `Being made` shows beside the header at some poll; the button `Save to Library` is disabled at that poll; the thread shows no report row for the running turn |
| 4 | Wait until the turn is answered (up to 180 s) | The status text is gone; under the answer a row with the report's title and the line `Report · open on the right`; the control `Version <v>` shows (note the report id from the address as R5, and `GET $T/reports/pages/R5` answers a `version` equal to the one on screen); `Save to Library` is enabled; the page has a heading and at least one section heading |
| 5 | While the page shows, send (Enter once) in K exactly: `Shorten the summary of the report to two sentences.` and poll as in the preconditions while the composer shows Stop | At some poll the row under the earlier answer reads `Report · open on the right · updating`; at that poll the status text `Updating` shows beside the header and the page still shows the text of the version before the change, with no grey waiting bars |
| 6 | Wait until the turn is answered (up to 180 s) | The row reads `Report · open on the right` (no `updating`); the status is gone; the control reads a version newer than the one of step 4 (`GET $T/reports/pages/R5` agrees); the page shows the new text |
| 7 | Send (Enter once) in K exactly: `Shorten the summary of the report to one sentence.`; at the first poll where the panel `Report` is open while the composer shows Stop, press `Close`; keep polling the report row until the turn ends | After Close the panel is gone and does not reopen; at some poll the row reads `Report · updating` (no `open on the right`); after the answer it reads `Report` |
| 8 | Open `http://localhost:5974/conversations/K?report=R5`, send (Enter once) exactly: `Rewrite every section of the report in a much longer form, with three paragraphs each.` and, as soon as the composer shows Stop, press the Stop button once | The turn ends as stopped; the status text `Not finished` shows beside the header only if the stopped turn had begun writing the report (otherwise no status shows: accept either, but never `Being made` or `Updating` after the stop); the row reads `Report · open on the right`; the page shows a complete version (`GET $T/reports/pages/R5` answers 200) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/reports/pages/R
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/reports/pages/R5
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/analyses/A
```

Then, in `http://localhost:5974/conversations`, select the conversation K and delete it (the unsaved report is removed with it).

The report R5 is unsaved and goes with the conversation K.
