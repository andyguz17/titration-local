# Validation 03 · Checking and resolving references

Feature: `report-artifact` · Epic: `02-report-service` · Ticket: `03-resolve-references`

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

- A1: `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VALR2-3 source","conversationId":"valr2-3-src","origin":{"kind":"assistant"}}'` ends with `201`; note `id` as `A`.
- A2: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/calculations/totals "${H[@]}" -d '{"language":"sql","code":"select 42 as total, '"'"'north'"'"' as site, 1 as n union all select 7, '"'"'south'"'"', 2 order by n","parameters":[],"reads":[]}'` ends with `200`.
- A3: `curl -s -X POST $T/analyses/A/calculations/totals/results "${H[@]}" -d '{"parameters":{}}'`; note `id` as `Q`; poll `curl -s "$T/analyses/A/calculation-results?ids=Q" "${H[@]}"` until `status` is `ok`; note its `dataAsOf` as `DQ`.
- A4: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/page "${H[@]}" -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALR2\"><Stat label=\"Total\" value=\"42\" /></AnalysisPage>;\n}\n","change":"First draft"}'` ends with `200`.
- A5: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/page "${H[@]}" -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALR2\"><Stat label=\"Total\" value=\"42\" /><Stat label=\"Second\" value=\"7\" /></AnalysisPage>;\n}\n","change":"Second block"}'` ends with `200`. Then `curl -s $T/analyses/A "${H[@]}"`; note `version` as `AV` (2 or more). Then `curl -s $T/analyses/A/versions/AV "${H[@]}"`; note `differs[0].fingerprint` as `B`.
- A6: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/library "${H[@]}"` ends with `201`.
- R1: `POST $T/reports/pages` with title `VALR2-3 report`, conversationId `valr2-3-conv`, analysisId A (newest version AV); note `id` as `R1`.
- R2: the same with title `VALR2-3 earlier` and `"analysisVersion":AV-1` (written as a number); note `id` as `R2`.
- TEXT, the text used below, as a JSON string: `Total {{totals.total}}, south {{totals.total#2}} at {{totals.site#2}}.\n\n::figure B · title \"Second block\"\n\n::to-write \"Discussion\"` with B replaced by the fingerprint.
- FIGURETEXT, a JSON string: `::figure B · title \"x\"` with B replaced by the fingerprint.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -w '\n%{http_code}\n' -X PUT $T/reports/pages/R1/text "${H[@]}" -d '{"source":"TEXT","change":"With references"}'` | 200; `version` "1.0.0" (the first write) |
| 2 | `curl -s $T/reports/pages/R1 "${H[@]}"` | `values.numbers` has 3 entries with `reference` "totals.total" (`value` 42, `row` 1), "totals.total#2" (`value` 7, `row` 2), "totals.site#2" (`value` "south"); each has `calculation` "totals", `dataAsOf` equal to DQ and `sourceDeleted` false |
| 3 | In the same answer, `values.figures` | 1 entry: `reference` B; `analysisId` A; `analysisVersion` AV; `block.fingerprint` B with a `line` and `order` that are positive numbers; `pageSource` is a text containing `Second`; `results` has an entry named "totals" with `rowCount` 2 and `dataAsOf` DQ; `sourceDeleted` false. The `::to-write` line makes no entry |
| 4 | In the same answer, `offers` | `calculations` has "totals" with `fields` containing "total", "site" and "n"; `blocks` has exactly 2 entries, each with a `fingerprint` of 64 hexadecimal characters, `line` and `order`; one of them has B |
| 5 | Writes of `{{totals.nothing}}`, `{{nope.total}}`, `{{totals.total#3}}`, `{{totals.total#0}}` and `::figure deadbeef · title \"x\"` (one request each, as `"source":"Text {{totals.nothing}}"` and so on, with `-w '\n%{http_code}\n'`) | Each is 422 with `code` "unknown-reference" and a `message` containing the reference as written (`totals.nothing`, `nope.total`, `totals.total#3`, `totals.total#0`, `deadbeef`) |
| 6 | `curl -s $T/reports/pages/R1/versions "${H[@]}"` | Exactly 1 item ("1.0.0"): the refused writes made nothing |
| 7 | Write `"source":"Only words, no reference."` to R1 | 200; `version` "1.1.0"; `GET` then shows `values.numbers` and `values.figures` empty |
| 8 | Write TEXT again to R1 (it becomes "1.2.0"). Then change the analysis: `PUT $T/analyses/A/calculations/totals` with code `select 99 as total, 'moved' as site, 1 as n union all select 98, 'moved', 2 order by n` (the same body form as A2), then the A3 request with `"refresh":true` added, poll to `ok`, then a new page version (the A5 body with `"change":"Moved"`). Then `GET $T/reports/pages/R1` | `values.numbers` are still 42, 7, "south" with `dataAsOf` DQ; the figure's `results` still show 2 rows from "totals" with `dataAsOf` DQ; `offers` is unchanged (2 blocks) |
| 9 | `curl -s -w '\n%{http_code}\n' -X PUT $T/reports/pages/R2/text "${H[@]}" -d '{"source":"FIGURETEXT"}'`, then a text with only `{{totals.total}}`; then `GET $T/reports/pages/R2` | The figure-only write is 422 `unknown-reference` (B was added by analysis version AV, which R2 is not pinned to); the number write is 200 and `GET` shows `values.numbers[0].value` 42 and `offers.blocks` has 1 entry |
| 10 | `curl -s -w '\n%{http_code}\n' $T/reports/pages/R1 "${X[@]}"` | 404; `code` "report-not-found" |
| 11 | `curl -s -w '\n%{http_code}\n' -X DELETE $T/analyses/A "${H[@]}"`, then `curl -s $T/reports/pages/R1 "${H[@]}"` | The delete is 204 (when it is refused with 409 the step is reported as failed); `GET` is 200; `analysis.deleted` true; every entry of `values.numbers` and `values.figures` has `sourceDeleted` true and no `value`, no `results` and no `pageSource`; `source` still holds the text |
| 12 | Write `"source":"After deletion {{totals.total}}"` to R1 | 200; the new version is the next one; `values.numbers[0].sourceDeleted` is true |
| 13 | `curl -s $T/openapi/v1.json | python3 -c "import sys; t=sys.stdin.read(); print('unknown-reference' in t, 'sourceDeleted' in t, 'offers' in t)"` | `True True True` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
curl -s -X POST $T/reports/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valr2-3-conv"]}'
curl -s -X POST $T/analyses/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valr2-3-src"]}'
curl -s -X DELETE $T/analyses/A "${H[@]}"
```
