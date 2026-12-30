# Validation 02 · Writing the text and the report's versions

Feature: `report-artifact` · Epic: `02-report-service` · Ticket: `02-write-and-versions`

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

- A1: `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VALR2-2 source","conversationId":"valr2-2-src","origin":{"kind":"assistant"}}'` ends with `201`; note `id` as `A`.
- A2: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/calculations/totals "${H[@]}" -d '{"language":"sql","code":"select 42 as total, '"'"'north'"'"' as site, 1 as n union all select 7, '"'"'south'"'"', 2 order by n","parameters":[],"reads":[]}'` ends with `200`.
- A3: `curl -s -X POST $T/analyses/A/calculations/totals/results "${H[@]}" -d '{"parameters":{}}'`; note `id` as `Q`; poll `curl -s "$T/analyses/A/calculation-results?ids=Q" "${H[@]}"` until `status` is `ok`; note its `dataAsOf` as `DQ`.
- A4: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/page "${H[@]}" -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALR2\"><Stat label=\"Total\" value=\"42\" /></AnalysisPage>;\n}\n","change":"First draft"}'` ends with `200`.
- A5: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/page "${H[@]}" -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALR2\"><Stat label=\"Total\" value=\"42\" /><Stat label=\"Second\" value=\"7\" /></AnalysisPage>;\n}\n","change":"Second block"}'` ends with `200`. Then `curl -s $T/analyses/A "${H[@]}"`; note `version` as `AV` (2 or more). Then `curl -s $T/analyses/A/versions/AV "${H[@]}"`; note `differs[0].fingerprint` as `B`.
- A6: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/library "${H[@]}"` ends with `201`.
- R1: `POST $T/reports/pages` with title `VALR2-2 report`, conversationId `valr2-2-conv`, analysisId A; note `id` as `R1` (its `version` is null: nothing is written yet). Every request below carries the shell headers; `-w '\n%{http_code}\n'` is added where a status is expected.

## Steps

| # | Do | Expect |
|---|---|---|
| 0 | `curl -s $T/reports/pages/R1/versions "${H[@]}"`, then `curl -s $T/reports/pages/R1 "${H[@]}"` | `items` is an empty list; the report's `version` is null and `source` is "" |
| 1 | `curl -s -w '\n%{http_code}\n' -X PUT $T/reports/pages/R1/text "${H[@]}" -H 'X-Turn-Id: valr2-2-t1' -d '{"source":"# One\n\nFirst.","change":"First text"}'` | 200; `version` "1.0.0" |
| 2 | `curl -s -w '\n%{http_code}\n' -X PUT $T/reports/pages/R1/text "${H[@]}" -d '{"source":"# Two\n\nSecond.","change":"Second text"}'` | 200; `version` "1.1.0" |
| 3 | `curl -s -w '\n%{http_code}\n' -X PUT $T/reports/pages/R1/text "${H[@]}" -H 'X-Turn-Id: valr2-2-t3' -d '{"source":"# Three\n\nThird.","change":"Third text"}'` | 200; `version` "1.2.0" |
| 4 | `curl -s $T/reports/pages/R1 "${H[@]}"` | `version` "1.2.0"; `source` is "# Three\n\nThird." (as written); `title` and `analysis` unchanged |
| 5 | `curl -s $T/reports/pages/R1/versions "${H[@]}"` | `items` has 3 entries in order "1.2.0", "1.1.0", "1.0.0"; `latest` true only on the first; "1.0.0" has `description` "First text" and `madeInTurn` "valr2-2-t1"; "1.1.0" has `madeInTurn` null; "1.2.0" has `madeInTurn` "valr2-2-t3"; every `madeAt` is a timestamp of today and `madeBy` is "Maya Okafor" |
| 6 | `curl -s $T/reports/pages/R1/versions/1.0.0 "${H[@]}"` | 200; `version` "1.0.0"; `source` is "# One\n\nFirst."; `latest` false |
| 7 | `curl -s -w '\n%{http_code}\n' $T/reports/pages/R1/versions/9.9.0 "${H[@]}"`, then the same with `abc` | Both 404 with `code` "version-not-found" |
| 8 | `curl -s -w '\n%{http_code}\n' -X POST $T/reports/pages/R1/versions/1.0.0/start "${H[@]}" -H 'Idempotency-Key: valr2-2-k1' -d '{"change":"Back to the first text"}'` | 201; `version` "1.3.0"; `madeFrom` "1.0.0"; `description` "Back to the first text" |
| 9 | `curl -s $T/reports/pages/R1 "${H[@]}"`; `curl -s $T/reports/pages/R1/versions/1.1.0 "${H[@]}"`; `curl -s $T/reports/pages/R1/versions/1.2.0 "${H[@]}"` | The report is "1.3.0" with `source` "# One\n\nFirst."; "1.1.0" still holds "# Two\n\nSecond." and "1.2.0" "# Three\n\nThird." |
| 10 | The step 8 request again, same key | 200 (not 201); `version` "1.3.0"; `GET .../versions` still has exactly 4 items |
| 11 | `curl -s -w '\n%{http_code}\n' -X POST $T/reports/pages/R1/versions/1.3.0/start "${H[@]}" -H 'Idempotency-Key: valr2-2-k2' -d '{}'` | 409; `code` "version-is-latest" |
| 12 | The step 8 request without the `Idempotency-Key` header | 400; `code` "idempotency-key-required" |
| 13 | `curl -s -w '\n%{http_code}\n' -X PUT $T/reports/pages/R1/text "${H[@]}" -d '{"change":"x"}'`; then a write with a `change` of 121 letters `a` | Both 400; `code` "invalid_body" |
| 14 | `curl -s -w '\n%{http_code}\n' -X PUT $T/reports/pages/R1/text "${X[@]}" -d '{"source":"x"}'`; then `GET .../versions`, `GET .../versions/1.0.0` and the start request with `"${X[@]}"` (new key) | All 404 with `code` "report-not-found" |
| 15 | `curl -s $T/openapi/v1.json | python3 -c "import sys; t=sys.stdin.read(); print(all(k in t for k in ['WritePageReportText','ListPageReportVersions','GetPageReportVersion','StartFromPageReportVersion']))"` | `True` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
curl -s -X POST $T/reports/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valr2-2-conv"]}'
curl -s -X POST $T/analyses/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valr2-2-src"]}'
curl -s -X DELETE $T/analyses/A "${H[@]}"
```
