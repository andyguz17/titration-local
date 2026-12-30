# Validation 04 · Saving a report to the Library

Feature: `report-artifact` · Epic: `02-report-service` · Ticket: `04-save-to-library`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5962/library` prints `200`.

## Preconditions

Shell preamble for every command (typed once per shell):

```sh
T=http://localhost:5962; H=(-H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json'); X=(-H 'X-Organization-Id: other-organization' -H 'Content-Type: application/json')
```

Fixture, the saved analysis A (run once, in this order; "poll" means repeat every second, at most 60 times, until no status is `queued` or `running`):

- A1: `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VALR2-4 source","conversationId":"valr2-4-src","origin":{"kind":"assistant"}}'` ends with `201`; note `id` as `A`.
- A2: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/calculations/totals "${H[@]}" -d '{"language":"sql","code":"select 42 as total, '"'"'north'"'"' as site, 1 as n union all select 7, '"'"'south'"'"', 2 order by n","parameters":[],"reads":[]}'` ends with `200`.
- A3: `curl -s -X POST $T/analyses/A/calculations/totals/results "${H[@]}" -d '{"parameters":{}}'`; note `id` as `Q`; poll `curl -s "$T/analyses/A/calculation-results?ids=Q" "${H[@]}"` until `status` is `ok`; note its `dataAsOf` as `DQ`.
- A4: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/page "${H[@]}" -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALR2\"><Stat label=\"Total\" value=\"42\" /></AnalysisPage>;\n}\n","change":"First draft"}'` ends with `200`.
- A5: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/page "${H[@]}" -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALR2\"><Stat label=\"Total\" value=\"42\" /><Stat label=\"Second\" value=\"7\" /></AnalysisPage>;\n}\n","change":"Second block"}'` ends with `200`. Then `curl -s $T/analyses/A "${H[@]}"`; note `version` as `AV` (2 or more). Then `curl -s $T/analyses/A/versions/AV "${H[@]}"`; note `differs[0].fingerprint` as `B`.
- A6: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/library "${H[@]}"` ends with `201`.
- R1: `POST $T/reports/pages` with title `VALR2-4 report`, conversationId `valr2-4-conv`, analysisId A; note `id` as `R1` (no text written yet: `version` null).
- R2: the same with title `VALR2-4 other report` and conversationId `valr2-4-conv`; note `id` as `R2`; write the text `Words.` to it (`PUT $T/reports/pages/R2/text`, `{"source":"Words.","change":"Words"}`, which makes its version 1.0.0) and leave it unsaved.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -w '\n%{http_code}\n' -X PUT $T/reports/pages/R1/library "${H[@]}"` | 409; `code` "report-not-written" |
| 2 | `curl -s -w '\n%{http_code}\n' -X PUT $T/reports/pages/R1/text "${H[@]}" -d '{"source":"# Title\n\nA sentence.","change":"First text"}'` | 200; `version` "1.0.0" |
| 3 | `curl -s -w '\n%{http_code}\n' -X PUT $T/reports/pages/R1/library "${H[@]}"` | 201; `inLibrary` true; `savedAt` a timestamp of today (note as S1); `savedBy` "Maya Okafor" |
| 4 | The same request again | 200; `savedAt` is S1 |
| 5 | `curl -s $T/reports/pages/R1 "${H[@]}"`; `curl -s $T/reports/pages/R1/versions "${H[@]}"` | `inLibrary` true, `savedAt` S1, `version` "1.0.0", `source` "# Title\n\nA sentence."; the list has exactly 1 item ("1.0.0") |
| 6 | `curl -s "$T/library?q=VALR2-4%20report" "${H[@]}"` | `items` has exactly 1 entry: `id` R1, `kind` "report", `title` "VALR2-4 report", `origin.kind` "assistant", `version` "1.0.0", `dataAsOf` equal to DQ, `owner` "Maya Okafor", `updatedAt` of today; R2 (unsaved) is absent; `counts.reports` 1, `counts.analyses` 0, `counts.all` 1 |
| 7 | `curl -s "$T/library?kind=report" "${H[@]}"` | Every item has `kind` "report"; R1 is among them; `counts.all` equals `counts.reports` |
| 8 | `curl -s "$T/library?kind=analysis" "${H[@]}"` | No item has `kind` "report"; `counts.analyses` equals `counts.all` minus `counts.reports` of the unfiltered list (`GET $T/library`) |
| 9 | `curl -s $T/library "${H[@]}"` and compare | `counts.all` equals `counts.analyses` plus `counts.reports`; A (saved analysis "VALR2-4 source") is also listed with `kind` "analysis" and a numeric `version`; R1 and A are ordered by `updatedAt`, newest first |
| 10 | `curl -s "$T/library?q=VALR2-4" "${H[@]}"`, then `q=zzzz-no-such-name` | The first lists exactly R1 (kind "report") and A (kind "analysis"); the second has no items and `counts.all` 0 |
| 11 | `curl -s -w '\n%{http_code}\n' "$T/library?kind=memo" "${H[@]}"` | 400; `code` "library-kind-unknown" |
| 12 | `curl -s "$T/library?q=VALR2-4" "${X[@]}"`; `curl -s -w '\n%{http_code}\n' -X PUT $T/reports/pages/R2/library "${X[@]}"` | The list has no items; the save is 404 with `code` "report-not-found" |
| 13 | `curl -s $T/openapi/v1.json | python3 -c "import sys; t=sys.stdin.read(); print('SavePageReportToLibrary' in t, 'reports' in t, '\"report\"' in t)"` | `True True True` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
curl -s -X POST $T/reports/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valr2-4-conv"]}'
curl -s -X POST $T/analyses/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valr2-4-src"]}'
curl -s -X DELETE $T/analyses/A "${H[@]}"
# R1 is saved, so it stays until it is removed by id:
curl -s -X DELETE $T/reports/pages/R1 "${H[@]}"
```
