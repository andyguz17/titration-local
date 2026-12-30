# Validation 03 · Source of a report

Feature: `report-artifact` · Epic: `05-report-in-conversation` · Ticket: `03-source-view`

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
  1. `curl -s -X POST $T/analyses/pages -d '{"title":"VALR3 Source","conversationId":"K","origin":{"kind":"assistant"}}'` -> 201, note `id` as A.
  2. `curl -s -X PUT $T/analyses/A/calculations/pending_totals -d '{"language":"sql","code":"select 18.6 as rate, 2134 as n, 1 as k union all select 19.9, 11482, 2 order by k","parameters":[],"reads":[]}'` -> 200.
  3. `curl -s -X POST $T/analyses/A/calculations/pending_totals/results -d '{"parameters":{}}'`; note `id` as `Q`; poll `curl -s "$T/analyses/A/calculation-results?ids=Q"` until `status` is `ok`.
  4. `curl -s -X PUT $T/analyses/A/page -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALR3 Source\"><Stat label=\"Total\" value=\"42\" /><Stat label=\"Second\" value=\"7\" /></AnalysisPage>;\n}\n","change":"First draft"}'` -> 200.
  5. `curl -s -X PUT $T/analyses/A/library` -> 201 (saved to the Library).
  6. `curl -s $T/analyses/A` -> note `version` as AV; `curl -s $T/analyses/A/versions/AV` -> note `differs[0].fingerprint` as FP (the identity of the first block of the page).
- Report R: `curl -s -X POST $T/reports/pages -d '{"title":"VALR3 Report","conversationId":"K","analysisId":"A"}'` → 201, note `id` as R (its `version` is null: nothing is written yet).
- Report text T1: write this to `$D/t1.md`, with FP replaced:
  ```
  # VALR3 Briefing

  ## Summary
  The rate was {{pending_totals.rate}} and the count {{pending_totals.n#2}}.

  ## Findings
  ::figure FP · title "VALR3 Rate card"

  ## For discussion
  ::to-write "VALR3 points still to be written."
  ```
  Then `curl -s -X PUT $T/reports/pages/R/text -d "$(python3 -c 'import json;print(json.dumps({"source":open("'$D'/t1.md").read(),"change":"First text"}))')"` → 200; the answered `version` is `1.0.0` (note it as V1).
- Second version: the same with `$D/t2.md` (T1 with the Summary line changed to `A shorter summary: {{pending_totals.rate}}.`) and change `Shorter summary` → 200; the answered `version` is `1.1.0` (note it as V2). The steps compare the page with the service's own answers.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5974/conversations/K?report=R` and press `Source` | The address holds `view=source`; the panel shows the text of V2 with line numbers at the left; the first line is `# VALR3 Briefing`; the number of numbered lines equals the number of lines of `source` in `GET $T/reports/pages/R` (count with `python3 -c`) |
| 2 | Read the lines | The texts `{{pending_totals.rate}}`, `{{pending_totals.n#2}}`, `::figure` followed by the identity FP, and `::to-write "VALR3 points still to be written."` are on screen as written; the summary line reads `A shorter summary: {{pending_totals.rate}}.`; no resolved number such as `18.6` appears on the lines |
| 3 | Click on a line of the text and type `zzz` | Nothing is inserted; `zzz` is not on the page; no editable field (role textbox) exists in the panel body |
| 4 | Reload the page | The address still holds `view=source` and the same numbered text shows |
| 5 | Press `Visual` | The page of paper shows (the heading `VALR3 Briefing`); the address has no `view`; the numbered lines are gone |
| 6 | Open `http://localhost:5974/conversations/K?report=R&version=V1&view=source` | The line under the header is the tinted earlier-version line (`Version V1 of 2`); the text shows the V1 summary line `The rate was {{pending_totals.rate}} and the count {{pending_totals.n#2}}.` and not `A shorter summary:` |
| 7 | Press `Back to version V2` | The address holds `view=source` and no `version`; the text shows `A shorter summary:` |
| 8 | `curl -s -X POST $T/reports/pages -d '{"title":"VALR3 Empty","conversationId":"K","analysisId":"A"}'` (note `id` as E), then open `http://localhost:5974/conversations/K?report=E&view=source` | The text `Nothing is written yet.` shows in the panel |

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

The report E is unsaved and goes with the conversation K.
