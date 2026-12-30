# Validation 04 · Save to Library and its lines

Feature: `report-artifact` · Epic: `05-report-in-conversation` · Ticket: `04-save-and-status-lines`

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
  1. `curl -s -X POST $T/analyses/pages -d '{"title":"VALR4 Source","conversationId":"K","origin":{"kind":"assistant"}}'` -> 201, note `id` as A.
  2. `curl -s -X PUT $T/analyses/A/calculations/pending_totals -d '{"language":"sql","code":"select 18.6 as rate, 2134 as n, 1 as k union all select 19.9, 11482, 2 order by k","parameters":[],"reads":[]}'` -> 200.
  3. `curl -s -X POST $T/analyses/A/calculations/pending_totals/results -d '{"parameters":{}}'`; note `id` as `Q`; poll `curl -s "$T/analyses/A/calculation-results?ids=Q"` until `status` is `ok`.
  4. `curl -s -X PUT $T/analyses/A/page -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALR4 Source\"><Stat label=\"Total\" value=\"42\" /><Stat label=\"Second\" value=\"7\" /></AnalysisPage>;\n}\n","change":"First draft"}'` -> 200.
  5. `curl -s -X PUT $T/analyses/A/library` -> 201 (saved to the Library).
  6. `curl -s $T/analyses/A` -> note `version` as AV; `curl -s $T/analyses/A/versions/AV` -> note `differs[0].fingerprint` as FP (the identity of the first block of the page).
- Report R: `curl -s -X POST $T/reports/pages -d '{"title":"VALR4 Report","conversationId":"K","analysisId":"A"}'` → 201, note `id` as R (its `version` is null: nothing is written yet).
- Report text T1: write this to `$D/t1.md`, with FP replaced:
  ```
  # VALR4 Briefing

  ## Summary
  The rate was {{pending_totals.rate}} and the count {{pending_totals.n#2}}.

  ## Findings
  ::figure FP · title "VALR4 Rate card"

  ## For discussion
  ::to-write "VALR4 points still to be written."
  ```
  Then `curl -s -X PUT $T/reports/pages/R/text -d "$(python3 -c 'import json;print(json.dumps({"source":open("'$D'/t1.md").read(),"change":"First text"}))')"` → 200; the answered `version` is `1.0.0` (note it as V1).
- Second version: the same with `$D/t2.md` (T1 with the Summary line changed to `A shorter summary: {{pending_totals.rate}}.`) and change `Shorter summary` → 200; the answered `version` is `1.1.0` (note it as V2). The steps compare the page with the service's own answers.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s $T/reports/pages/R/versions` (note the number of entries as N) and `curl -s $T/reports/pages/R` (note `version` as VS) | 200 both; N is 2 or more; the report is not in the Library |
| 2 | Open `http://localhost:5974/conversations/K?report=R` | The panel shows the subtitle `Report · draft, not saved yet · made by the Assistant`, the button `Save to Library` enabled, and no `Saved to the Library` text in the Conversation |
| 3 | Install a failing save: with `browser_run_code_unsafe` run `page.route('**/reports/pages/R/library', route => route.fulfill({status: 500, contentType: 'application/json', body: '{}'}))` and press `Save to Library` | Under the header, at the right of the line, the text `It could not be saved to the Library. Its versions are still here; save again.` shows; the subtitle still reads `draft, not saved yet`; the button `Save to Library` is still there and enabled; the Conversation has no `Saved to the Library` line |
| 4 | `curl -s $T/reports/pages/R` | `inLibrary` is false (the report is not saved) and `version` is VS |
| 5 | Remove the interception with `page.unroute('**/reports/pages/R/library')` and press `Save to Library` once | The failure text is gone; the subtitle reads `Report · in the Library · made by the Assistant`; the button `Save to Library` is gone; `Visual`, `Source`, `More` and `Close` are still there |
| 6 | Read the Conversation on the left | The line `Saved to the Library` shows exactly once, after the last answer of the Conversation |
| 7 | `curl -s $T/reports/pages/R/versions` and `curl -s $T/reports/pages/R` | Exactly N entries (no version added); `version` is VS; `inLibrary` is true |
| 8 | Reload `http://localhost:5974/conversations/K?report=R` | The line `Saved to the Library` is still under the answer once; the subtitle still reads `in the Library`; no `Save to Library` button; the control still reads `Version VS` |
| 9 | Create a report with no text: `curl -s -X POST $T/reports/pages -d '{"title":"VALR4 Empty","conversationId":"K","analysisId":"A"}'` (note `id` as E) and open `http://localhost:5974/conversations/K?report=E` | The button `Save to Library` is shown disabled |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/reports/pages/R
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/reports/pages/E
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/analyses/A
```

Then, in `http://localhost:5974/conversations`, select the conversation K and delete it (the unsaved report is removed with it).
