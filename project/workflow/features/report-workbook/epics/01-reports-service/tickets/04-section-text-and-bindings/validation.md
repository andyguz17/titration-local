# Validation 04 · Section text, bindings with their source, the Sources appendix

Feature: `report-workbook` · Epic: `01-reports-service` · Ticket: `04-section-text-and-bindings`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/health` prints `200`.

## Preconditions

- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `T` means `http://localhost:5562`; `A` means `tests-pending-at-discharge`, a published analysis of the stack. Type them literally in every command.
- A finished run exists and its id is RUN: read `curl -s H T/reports/sources/analyses/A/runs`; if `runs` is empty, send `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{}' T/analyses/A/runs` once (an answer 409 `run_in_progress` is fine: another validator started it) and read the list again every 15 seconds for up to 10 minutes. RUN is `runs[0].id`.
- A report of your own exists; its title is TITLE = `RW 0104 ` followed by the output of `date +%s`, and its id is RID: `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{"templateId":"executive-briefing","analysisId":"tests-pending-at-discharge","runId":"RUN","title":"TITLE"}' T/reports` answers 201 with `id`.
- NUM is the first entry of `numbers` in `curl -s H T/reports/sources/analyses/A/runs/RUN/outputs` (its `ref`, `title` and `value`); TAB is the first entry of `tables` (its `ref` and `title`).
- SID is the `id` of the first section in `curl -s H T/reports/RID`; APX is the `id` of the last one.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -w "\n%{http_code}" -X PUT H -d '{"source":"We counted {{NUM.ref}} this quarter."}' T/reports/RID/sections/SID` (NUM.ref replaced by the ref) | `200`; `state` `written`; `bindings` has 1 entry with `kind` `number`, `ref` NUM.ref, `value` equal to NUM.value, and `source` with non-empty `output`, `analysisName`, `version`, `runId` equal to RUN, `ranAt`, `dataAsOf` |
| 2 | `curl -s -w "\n%{http_code}" -X PUT H -d '{"source":"Bad {{nothing.here}}"}' T/reports/RID/sections/SID` | `422`; `"code":"unknown_binding"`; the body names `nothing.here` |
| 3 | `curl -s H T/reports/RID \| python3 -c "import json,sys; s=json.load(sys.stdin)['sections'][0]; print(s['source'].startswith('We counted'), len(s['bindings']))"` | `True 1` |
| 4 | PUT `{"source":"We counted {{NUM.ref}} and 42 by hand.\n\n::table TAB.ref"}` to the same section | 200; `bindings` has 2 entries: the number and one with `kind` `table`, `ref` TAB.ref and a payload with columns and 1 or more rows; no binding for 42 |
| 5 | `curl -s H T/reports/RID \| python3 -c "import json,sys; s=json.load(sys.stdin)['sections'][-1]; print(s['kind'], s['title'])"`; read the appendix in the same answer | `appendix Sources`; it names the analysis and the run and lists the outputs of NUM and TAB once each |
| 6 | `curl -s "T/reports?search=RW%200104" H \| python3 -c "import json,sys; print([x['waitingFor'] for x in json.load(sys.stdin)['reports'] if x['id']=='RID'])"` | `['3 sections empty']` |
| 7 | `curl -s -o /dev/null -w "%{http_code}" -X PUT H -d '{"source":"x"}' T/reports/RID/sections/APX` | `409` |
| 8 | PUT `{"source":""}` to SID, then repeat step 6 | 200 with `state` `empty` and no bindings; then `['4 sections empty']` |
| 9 | `curl -s -o /dev/null -w "%{http_code}" -X PUT -H "X-Organization-Id: other-org" -H "Content-Type: application/json" -d '{"source":"x"}' T/reports/RID/sections/SID` | `404` or `400`; never `200` |
| 10 | `grep -c '"/reports/{id}/sections/{sectionId}"' services/titration/openapi/titration.json` (in the worktree) | `1` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Reports cannot be deleted in this feature; the ones you created stay.

```sh
nothing
```
