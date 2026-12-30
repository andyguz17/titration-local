# Validation 05 · Which reports use an analysis

Feature: `report-artifact` · Epic: `02-report-service` · Ticket: `05-used-in-query`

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

- A1: `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VALR2-5 source","conversationId":"valr2-5-src","origin":{"kind":"assistant"}}'` ends with `201`; note `id` as `A`.
- A2: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/calculations/totals "${H[@]}" -d '{"language":"sql","code":"select 42 as total, '"'"'north'"'"' as site, 1 as n union all select 7, '"'"'south'"'"', 2 order by n","parameters":[],"reads":[]}'` ends with `200`.
- A3: `curl -s -X POST $T/analyses/A/calculations/totals/results "${H[@]}" -d '{"parameters":{}}'`; note `id` as `Q`; poll `curl -s "$T/analyses/A/calculation-results?ids=Q" "${H[@]}"` until `status` is `ok`; note its `dataAsOf` as `DQ`.
- A4: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/page "${H[@]}" -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALR2\"><Stat label=\"Total\" value=\"42\" /></AnalysisPage>;\n}\n","change":"First draft"}'` ends with `200`.
- A5: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/page "${H[@]}" -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALR2\"><Stat label=\"Total\" value=\"42\" /><Stat label=\"Second\" value=\"7\" /></AnalysisPage>;\n}\n","change":"Second block"}'` ends with `200`. Then `curl -s $T/analyses/A "${H[@]}"`; note `version` as `AV` (2 or more). Then `curl -s $T/analyses/A/versions/AV "${H[@]}"`; note `differs[0].fingerprint` as `B`.
- A6: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/library "${H[@]}"` ends with `201`.
- R1: `POST $T/reports/pages` with title `VALR2-5 on newest`, conversationId `valr2-5-conv`, analysisId A (no version); note `id` as `R1`.
- R2: the same with title `VALR2-5 on earlier`, `"analysisVersion":AV-1`; note `id` as `R2`; write `Words.` to it and save it (`PUT $T/reports/pages/R2/library`, 201).
- N, an analysis no report uses: A1 with title `VALR2-5 unused` and conversationId `valr2-5-unused`; note `id` as `N`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -w '\n%{http_code}\n' $T/analyses/A/used-in "${H[@]}"` | 200; a JSON array of 2 items; the first is R2 (`reportId` R2, `title` "VALR2-5 on earlier", `reportVersion` "1.0.0", `inLibrary` true, `conversationId` "valr2-5-conv", `usesAnalysisVersion` AV-1, `isNewestAnalysisVersion` false); the second is R1 (`reportVersion` null, `inLibrary` false, `usesAnalysisVersion` AV, `isNewestAnalysisVersion` true) |
| 2 | Write `Newer.` to R1 (`PUT $T/reports/pages/R1/text`, `{"source":"Newer.","change":"x"}`), then the step 1 request | R1 is now first and its `reportVersion` is "1.0.0" |
| 3 | Write a new page version of A (the A5 body with `"change":"Newer analysis"`), then the step 1 request | Still 2 items; R1 has `isNewestAnalysisVersion` false now and `usesAnalysisVersion` AV |
| 4 | `curl -s -w '\n%{http_code}\n' $T/analyses/N/used-in "${H[@]}"` | 200; the body is `[]` |
| 5 | `curl -s -w '\n%{http_code}\n' $T/analyses/valr2-5-no-such-analysis/used-in "${H[@]}"` | 404; `code` "analysis-not-found" |
| 6 | `curl -s -w '\n%{http_code}\n' $T/analyses/A/used-in "${X[@]}"` | 404; the body names none of the reports |
| 7 | `curl -s $T/openapi/v1.json | python3 -c "import sys; t=sys.stdin.read(); print('ListAnalysisUsedIn' in t, 'isNewestAnalysisVersion' in t)"` | `True True` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
curl -s -X POST $T/reports/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valr2-5-conv"]}'
curl -s -X POST $T/analyses/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valr2-5-src"]}'
curl -s -X DELETE $T/analyses/A "${H[@]}"
curl -s -X DELETE $T/reports/pages/R2 "${H[@]}"
curl -s -X DELETE $T/analyses/N "${H[@]}"
```
