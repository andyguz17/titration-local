# Validation 06 · Removing reports with their Conversation

Feature: `report-artifact` · Epic: `02-report-service` · Ticket: `06-delete-with-conversation`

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

- A1: `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VALR2-6 source","conversationId":"valr2-6-src","origin":{"kind":"assistant"}}'` ends with `201`; note `id` as `A`.
- A2: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/calculations/totals "${H[@]}" -d '{"language":"sql","code":"select 42 as total, '"'"'north'"'"' as site, 1 as n union all select 7, '"'"'south'"'"', 2 order by n","parameters":[],"reads":[]}'` ends with `200`.
- A3: `curl -s -X POST $T/analyses/A/calculations/totals/results "${H[@]}" -d '{"parameters":{}}'`; note `id` as `Q`; poll `curl -s "$T/analyses/A/calculation-results?ids=Q" "${H[@]}"` until `status` is `ok`; note its `dataAsOf` as `DQ`.
- A4: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/page "${H[@]}" -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALR2\"><Stat label=\"Total\" value=\"42\" /></AnalysisPage>;\n}\n","change":"First draft"}'` ends with `200`.
- A5: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/page "${H[@]}" -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALR2\"><Stat label=\"Total\" value=\"42\" /><Stat label=\"Second\" value=\"7\" /></AnalysisPage>;\n}\n","change":"Second block"}'` ends with `200`. Then `curl -s $T/analyses/A "${H[@]}"`; note `version` as `AV` (2 or more). Then `curl -s $T/analyses/A/versions/AV "${H[@]}"`; note `differs[0].fingerprint` as `B`.
- A6: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/library "${H[@]}"` ends with `201`.
- C1 (draft) and C2 (saved), both in conversation `valr2-6-c` : `POST $T/reports/pages` twice with titles `VALR2-6 draft` and `VALR2-6 saved`; note the ids as `C1`, `C2`; write `Words {{totals.total}}` to C2 (`{"source":"Words {{totals.total}}","change":"Words"}`) and save it (`PUT $T/reports/pages/C2/library`, 201).
- D1 (draft), conversation `valr2-6-d`, title `VALR2-6 other`; note `id` as `D1`.
- E1 (saved), conversation `valr2-6-e`, title `VALR2-6 to delete`; write `Words.` and save it; note `id` as `E1`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -w '\n%{http_code}\n' -X POST $T/reports/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valr2-6-c"]}'` | 204 |
| 2 | `curl -s -o /dev/null -w '%{http_code}' $T/reports/pages/C1 "${H[@]}"`; the same for C2 and D1 | 404 for C1; 200 for C2; 200 for D1 |
| 3 | `curl -s "$T/reports/pages?conversationId=valr2-6-c" "${H[@]}"`; `curl -s $T/analyses/A/used-in "${H[@]}"` | The first lists only C2; the second lists exactly C2, D1 and E1 and not C1; `curl -s -o /dev/null -w '%{http_code}' $T/analyses/A "${H[@]}"` is 200 (the analysis stays) |
| 4 | `curl -s -w '\n%{http_code}\n' -X POST $T/reports/pages/delete-by-conversation "${H[@]}" -d '{}'`; then with `{"conversationIds":[""]}`; then with `{"conversationIds":["valr2-6-nothing"]}` | 400 `invalid_body`; 400 `invalid_body`; 204 |
| 5 | `curl -s -w '\n%{http_code}\n' -X POST $T/reports/pages/delete-by-conversation "${X[@]}" -d '{"conversationIds":["valr2-6-d"]}'`, then `curl -s -o /dev/null -w '%{http_code}' $T/reports/pages/D1 "${H[@]}"` | 204; 200 (nothing of this Organization was removed) |
| 6 | `curl -s -w '\n%{http_code}\n' -X DELETE $T/reports/pages/E1 "${X[@]}"`, then `-X DELETE ... "${H[@]}"`, then `curl -s -o /dev/null -w '%{http_code}' $T/reports/pages/E1 "${H[@]}"`, then `curl -s "$T/library?q=VALR2-6%20to%20delete" "${H[@]}"` | 404 `report-not-found`; 204; 404; the Library list has no items |
| 7 | `curl -s -w '\n%{http_code}\n' -X DELETE $T/reports/pages/valr2-6-no-such-report "${H[@]}"` | 404; `code` "report-not-found" |
| 8 | `curl -s -w '\n%{http_code}\n' -X DELETE $T/analyses/A "${H[@]}"` | 204 (a refusal here is reported as failed) |
| 9 | `curl -s $T/reports/pages/C2 "${H[@]}"` | 200; `analysis.deleted` true; `analysis.title` "VALR2-6 source"; `analysis.version` AV; `inLibrary` true; `source` is "Words {{totals.total}}"; `values.numbers[0].sourceDeleted` true and it has no `value` |
| 10 | `curl -s $T/reports/pages/C2/versions "${H[@]}"`; `curl -s -o /dev/null -w '%{http_code}' $T/reports/pages/C2/versions/1.0.0 "${H[@]}"`; `curl -s "$T/library?q=VALR2-6%20saved" "${H[@]}"` | The list has 1 item ("1.0.0"); the version opens with 200; the Library lists C2 as a report |
| 11 | `curl -s -w '\n%{http_code}\n' $T/analyses/A/used-in "${H[@]}"` | 404 |
| 12 | `curl -s $T/openapi/v1.json | python3 -c "import sys; t=sys.stdin.read(); print('DeleteConversationReports' in t, 'DeletePageReport' in t)"` | `True True` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
curl -s -X DELETE $T/reports/pages/C2 "${H[@]}"
curl -s -X POST $T/reports/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valr2-6-d","valr2-6-e"]}'
curl -s -X POST $T/analyses/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valr2-6-src"]}'
curl -s -X DELETE $T/analyses/A "${H[@]}"   # already gone after step 8: 404 is fine
```
