# Validation 01 · The row and the report panel

Feature: `report-artifact` · Epic: `05-report-in-conversation` · Ticket: `01-row-and-panel`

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
  1. `curl -s -X POST $T/analyses/pages -d '{"title":"VALR1 Source","conversationId":"K","origin":{"kind":"assistant"}}'` -> 201, note `id` as A.
  2. `curl -s -X PUT $T/analyses/A/calculations/pending_totals -d '{"language":"sql","code":"select 18.6 as rate, 2134 as n, 1 as k union all select 19.9, 11482, 2 order by k","parameters":[],"reads":[]}'` -> 200.
  3. `curl -s -X POST $T/analyses/A/calculations/pending_totals/results -d '{"parameters":{}}'`; note `id` as `Q`; poll `curl -s "$T/analyses/A/calculation-results?ids=Q"` until `status` is `ok`.
  4. `curl -s -X PUT $T/analyses/A/page -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALR1 Source\"><Stat label=\"Total\" value=\"42\" /><Stat label=\"Second\" value=\"7\" /></AnalysisPage>;\n}\n","change":"First draft"}'` -> 200.
  5. `curl -s -X PUT $T/analyses/A/library` -> 201 (saved to the Library).
  6. `curl -s $T/analyses/A` -> note `version` as AV; `curl -s $T/analyses/A/versions/AV` -> note `differs[0].fingerprint` as FP (the identity of the first block of the page).
- Report R: `curl -s -X POST $T/reports/pages -d '{"title":"VALR1 Report","conversationId":"K","analysisId":"A"}'` → 201, note `id` as R (its `version` is null: nothing is written yet).
- Report text T1: write this to `$D/t1.md`, with FP replaced:
  ```
  # VALR1 Briefing

  ## Summary
  The rate was {{pending_totals.rate}} and the count {{pending_totals.n#2}}.

  ## Findings
  ::figure FP · title "VALR1 Rate card"

  ## For discussion
  ::to-write "VALR1 points still to be written."
  ```
  Then `curl -s -X PUT $T/reports/pages/R/text -d "$(python3 -c 'import json;print(json.dumps({"source":open("'$D'/t1.md").read(),"change":"First text"}))')"` → 200; the answered `version` is `1.0.0` (note it as V1).
- Second version: the same with `$D/t2.md` (T1 with the Summary line changed to `A shorter summary: {{pending_totals.rate}}.`) and change `Shorter summary` → 200; the answered `version` is `1.1.0` (note it as V2). The steps compare the page with the service's own answers.
- Report R2 whose analysis is deleted: repeat the analysis steps 1 to 6 (and its `FP2` is its `differs[0].fingerprint`) with the title `VALR1 Gone` (note `A2`), create `POST $T/reports/pages` with `{"title":"VALR1 Gone report","conversationId":"K","analysisId":"A2"}` (note `R2`), write a text with one number and a figure the same way (change `First text`), then `curl -s -X DELETE $T/analyses/A2` → 204 (when the service refuses it, the step is reported as failed). `GET $T/reports/pages/R2` must still answer 200.
- Browser steps read the page's visible texts and roles. The figure is drawn inside a frame: read it through the frame (`page.frameLocator('iframe')` or `page.frames()`), waiting up to 15 s.
- Failure and loading of a read are provoked with Playwright request interception (`browser_run_code_unsafe`: `page.route('**/reports/pages/R', route => route.fulfill({status: 500, contentType: 'application/json', body: '{}'}))`), removed with `page.unroute` before the next step.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5974/conversations/K?report=R` | The panel named `Report` is on the right; its header shows the title `VALR1 Report`, the buttons `Visual`, `Source`, `Save to Library`, `More` and `Close`; no panel named `Analysis`; the menu is a rail (icons only) |
| 2 | Read the subtitle under the title | `Report · draft, not saved yet · made by the Assistant` (the analysis A has no playbook) |
| 3 | Check `More` | It is disabled; its hint reads `Nothing here yet.` |
| 4 | Read the page of paper (Visual) | A heading `VALR1 Briefing`; the line `Prepared by` followed by a person's name, ` · `, and `Northgate Health` (compare with `GET $T/reports/pages/R` → `preparedBy`); the headings `Summary`, `Findings`, `For discussion`; the text `The rate was` followed by a number and `and the count` followed by a number; the text `VALR1 points still to be written.` as a slot; a Sources line beginning `Every underlined number and the figure come from the analysis VALR1 Source, version` |
| 5 | Read `GET $T/reports/pages/R` and take the resolved values it gives for the references `pending_totals.rate` and `pending_totals.n#2` | The two numbers on the page show those resolved values (for example 18.6 and 11482 as the calculation returns them, written the way the page of paper formats them); each is a link; hovering shows the title `From VALR1 Source, version 1` |
| 6 | Read the figure through the frame | The figure's own piece is shown with the line `From the analysis VALR1 Source, version 1` (and `data as of` when the version has a data date); the text `VALR1 Rate card` is its title |
| 7 | Press the first linked number | The address becomes `/conversations/K?analysis=A&version=1`; the panel named `Analysis` shows `VALR1 Source`; no panel named `Report` |
| 8 | Open `http://localhost:5974/conversations/K?report=R` again and press `Close` | The panel goes; the address is `/conversations/K` with no `report`; the menu is whole again (with `Recent`) |
| 9 | Open `http://localhost:5974/conversations/K?report=R2` | The panel `Report` shows `VALR1 Gone report`; in place of the number the text `source deleted`; the figure is a gap with `The analysis this figure came from was deleted.`; the Sources line reads `The analysis VALR1 Gone was deleted. Its numbers and its figure are no longer shown.`; the text `18.6` does not appear anywhere on the page |
| 10 | Open `http://localhost:5974/conversations/K?report=valr1-no-such-report` | The Close-only header and the text `This report does not exist.`; no title |
| 11 | Open `http://localhost:5974/conversations/K?report=R` with every request `GET **/reports/pages/R` answered 500 (intercepted) | The text `This report could not be loaded.` and `Nothing was lost. Try again in a moment.` and a button `Try again` |
| 12 | Remove the interception and press `Try again` | The panel shows the title `VALR1 Report` and the page |
| 13 | In conversation K send (Enter once) exactly: `Turn the analysis VALR1 Source into a report for the committee, with a summary and a findings section.` Wait up to 180 s until the composer's send button is no longer Stop | The turn ends answered. Under its answer there is a row whose title is the report's title and whose line is `Report · open on the right`; the address holds `?report=<id>` (note it as R3); the panel `Report` is on the right with a heading and at least one section heading |
| 14 | Press Close, then the row of step 13 | Close removes the panel and `report`; pressing the row opens it again at `/conversations/K?report=R3` |
| 15 | Open `http://localhost:5974/conversations/K?analysis=A` (the panel `Analysis` shows `VALR1 Source`), find the report row of step 13 under its answer, then press that row | While the analysis is open the report row's line reads `Report`; after pressing it the panel `Report` is on the right, the address has `report=R3` and no `analysis`, and the row line reads `Report · open on the right` |
| 16 | With `http://localhost:5974/conversations/K?report=R` open, send (Enter once) `Reply with the single word ready.` and read the request body of the `POST` to `/conversations/K/turns` in the network requests | Its `context` holds the item `{"kind":"report","id":"R","label":"VALR1 Report","version":{"open":2,"newest":2}}` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
for r in R R2 R3; do curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/reports/pages/$r; done
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/analyses/A
```

Then, in `http://localhost:5974/conversations`, select the conversation K and delete it (the unsaved report is removed with it).

The analysis A2 is already deleted (R3 is the report of step 13, an empty `R3` makes the loop's call a harmless 404).
