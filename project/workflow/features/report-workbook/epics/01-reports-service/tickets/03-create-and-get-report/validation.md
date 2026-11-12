# Validation 03 · Create a report from the template, read it, list reports

Feature: `report-workbook` · Epic: `01-reports-service` · Ticket: `03-create-and-get-report`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/health` prints `200`.

## Preconditions

- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `T` means `http://localhost:5562`; `A` means `tests-pending-at-discharge`, a published analysis of the stack. Type them literally in every command.
- A finished run exists and its id is RUN: read `curl -s H T/reports/sources/analyses/A/runs`; if `runs` is empty, send `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{}' T/analyses/A/runs` once (an answer 409 `run_in_progress` is fine: another validator started it) and read the list again every 15 seconds for up to 10 minutes. RUN is `runs[0].id`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -w "\n%{http_code}" -X POST H -H "Idempotency-Key: rw-0103-$(date +%s)" -d '{"templateId":"executive-briefing","analysisId":"tests-pending-at-discharge","runId":"RUN","title":"RW 0103 Alpha Briefing"}' T/reports`. Note the key you used as KEY and the `id` as RID | `201`; `status` `draft`; `version` `1.0.0`; 5 `sections`: four with `kind` `section` and `state` `empty`, the last with `kind` `appendix` and `title` `Sources` |
| 2 | Repeat step 1 with the same KEY | The same `id` as RID |
| 3 | `curl -s H T/reports/RID \| python3 -c "import json,sys; d=json.load(sys.stdin); print(d['analysis']['id'], d['run']['id']=='RUN', bool(d['dataAsOf']), [s['title'] for s in d['sections']])"` | `tests-pending-at-discharge True True ['One-page summary', 'Three findings', 'Three actions', 'Measurement plan', 'Sources']` |
| 4 | `curl -s "T/reports?search=alpha%20brief" H \| python3 -c "import json,sys; r=[x for x in json.load(sys.stdin)['reports'] if x['id']=='RID']; print(len(r), r[0]['waitingFor'], r[0]['approver'], r[0]['status'])"` | `1 4 sections empty None draft` |
| 5 | `curl -s "T/reports?status=draft" H \| grep -c RID; curl -s "T/reports?status=in-review" H \| grep -c RID` | `1` then `0` |
| 6 | POST as in step 1 with a new key and `"title":""` | 422 with `"code":"title_required"` |
| 7 | POST with a new key and `"templateId":"board-opportunity-review"` | 422 with `"code":"template_not_available"` |
| 8 | POST with a new key and `"runId":"nope"` | 422 with `"code":"run_not_found"` |
| 9 | `curl -s -o /dev/null -w "%{http_code}" H T/reports/nope` | `404` |
| 10 | `curl -s -o /dev/null -w "%{http_code}" -H "X-Organization-Id: other-org" T/reports/RID` | `404` or `400`; never `200` |
| 11 | `grep -c '"/reports"\|"/reports/{id}"' services/titration/openapi/titration.json` (in the worktree) | `2` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Reports cannot be deleted in this feature; the ones you created stay.

```sh
nothing
```
