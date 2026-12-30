# Validation 01 · The report model and creating a report

Feature: `report-artifact` · Epic: `02-report-service` · Ticket: `01-report-model-and-create`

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

- A1: `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VALR2-1 source","conversationId":"valr2-1-src","origin":{"kind":"assistant"}}'` ends with `201`; note `id` as `A`.
- A2: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/calculations/totals "${H[@]}" -d '{"language":"sql","code":"select 42 as total, '"'"'north'"'"' as site, 1 as n union all select 7, '"'"'south'"'"', 2 order by n","parameters":[],"reads":[]}'` ends with `200`.
- A3: `curl -s -X POST $T/analyses/A/calculations/totals/results "${H[@]}" -d '{"parameters":{}}'`; note `id` as `Q`; poll `curl -s "$T/analyses/A/calculation-results?ids=Q" "${H[@]}"` until `status` is `ok`; note its `dataAsOf` as `DQ`.
- A4: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/page "${H[@]}" -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALR2\"><Stat label=\"Total\" value=\"42\" /></AnalysisPage>;\n}\n","change":"First draft"}'` ends with `200`.
- A5: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/page "${H[@]}" -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALR2\"><Stat label=\"Total\" value=\"42\" /><Stat label=\"Second\" value=\"7\" /></AnalysisPage>;\n}\n","change":"Second block"}'` ends with `200`. Then `curl -s $T/analyses/A "${H[@]}"`; note `version` as `AV` (2 or more). Then `curl -s $T/analyses/A/versions/AV "${H[@]}"`; note `differs[0].fingerprint` as `B`.
- A6: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/library "${H[@]}"` ends with `201`.
- U, an analysis that is not saved: repeat A1 with title `VALR2-1 draft` and conversationId `valr2-1-draft`, then A4 against it (not A6); note its `id` as `U`.
- Every report made below uses conversationId `valr2-1-conv`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -w '\n%{http_code}\n' -X POST $T/reports/pages "${H[@]}" -d '{"title":"VALR2-1 report","conversationId":"valr2-1-conv","analysisId":"A"}'` (A replaced by its id) | Ends with `201`; `id` is a non-empty text, note it as `R1`; `version` is null; `analysis.id` is A; `analysis.version` is AV; `analysis.title` is "VALR2-1 source"; `analysis.dataAsOf` equals DQ |
| 2 | `curl -s $T/reports/pages/R1 "${H[@]}"` | 200; `title` "VALR2-1 report"; `source` is ""; `version` null; `conversationId` "valr2-1-conv"; `inLibrary` false; `savedAt` null; `preparedBy.person` "Maya Okafor"; `preparedBy.organization` is a non-empty text; `origin.kind` "assistant"; `analysis` equals the one of step 1 and `analysis.deleted` is false; `values.numbers` and `values.figures` are empty lists; `updatedAt` is a timestamp of today |
| 3 | Create with `"analysisVersion":AV-1` (the number one below AV, written as a number): same request as step 1 with title `VALR2-1 earlier` | 201; note `id` as `R2`; `analysis.version` is AV-1 (not AV) |
| 4 | `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/page "${H[@]}" -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALR2\"><Stat label=\"Total\" value=\"42\" /><Stat label=\"Second\" value=\"8\" /></AnalysisPage>;\n}\n","change":"Third"}'`, then `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/calculations/totals "${H[@]}" -d '{"language":"sql","code":"select 99 as total, 1 as n","parameters":[],"reads":[]}'`, then A3 again with `"refresh":true` added to the body; poll to `ok`. Then `curl -s $T/reports/pages/R1 "${H[@]}"` | Both writes end with `200`; R1 still answers `analysis.version` AV and `analysis.dataAsOf` DQ (unchanged) |
| 5 | Create a third report from A without `analysisVersion`, title `VALR2-1 newest` | 201; `analysis.version` is the analysis's new newest version (AV+1 or more, equal to `version` in `GET $T/analyses/A`) |
| 6 | Create from U (the unsaved analysis): same body as step 1 with `"analysisId":"U"` | 409; `code` is "analysis-not-in-library" |
| 7 | Create with `"analysisId":"valr2-1-no-such-analysis"` | 404; `code` is "analysis-not-found" |
| 8 | Create from A with `"analysisVersion":999` | 404; `code` is "version-not-found" |
| 9 | Create with the body `{"conversationId":"valr2-1-conv","analysisId":"A"}` (no title), then with `{"title":"VALR2-1 x","analysisId":"A"}` (no conversationId) | Both 400; `code` is "invalid_body" |
| 10 | `curl -s -w '\n%{http_code}\n' $T/reports/pages/R1 "${X[@]}"`; then the step 1 request with `"${X[@]}"` in place of `"${H[@]}"` | The first is 404 with `code` "report-not-found"; the second is 404 with `code` "analysis-not-found" |
| 11 | `curl -s $T/reports/pages/valr2-1-no-such-report "${H[@]}" -w '\n%{http_code}\n'` | 404; `code` is "report-not-found" |
| 12 | `curl -s $T/openapi/v1.json | python3 -c "import sys; t=sys.stdin.read(); print('CreatePageReport' in t, 'ListPageReports' in t, 'analysis-not-in-library' in t)"` | `True True True` |
| 13 | `curl -s "$T/reports/pages?conversationId=valr2-1-conv" "${H[@]}"`; then the same with `"${X[@]}"`; then with `conversationId=valr2-1-nothing`; then without the parameter, with `-w '\n%{http_code}\n'` | The first is a list of exactly 3 items (R1, R2 and the third report), each with `id`, `title`, `version` null, `inLibrary` false; the second and third are `[]`; the last is 400 with `code` "invalid_body" |
| 14 | `curl -s $T/reports "${H[@]}" -o /dev/null -w '%{http_code}'` | `200` (the earlier reports list still answers) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
curl -s -X POST $T/reports/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valr2-1-conv"]}'
curl -s -X POST $T/analyses/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valr2-1-conv","valr2-1-src","valr2-1-draft"]}'
curl -s -X DELETE $T/analyses/A "${H[@]}"
curl -s -X DELETE $T/analyses/U "${H[@]}"
```
