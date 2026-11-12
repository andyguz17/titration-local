# Validation 01 · New report in two steps

Feature: `report-workbook` · Epic: `03-new-report` · Ticket: `01-new-report-page`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/health` prints `200`.

## Preconditions

- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `T` means `http://localhost:5562`; `A` means `tests-pending-at-discharge`, a published analysis of the stack. Type them literally in every command.
- A finished run exists and its id is RUN: read `curl -s H T/reports/sources/analyses/A/runs`; if `runs` is empty, send `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{}' T/analyses/A/runs` once (an answer 409 `run_in_progress` is fine: another validator started it) and read the list again every 15 seconds for up to 10 minutes. RUN is `runs[0].id`.
- TITLE is `RW 0301 ` followed by the output of `date +%s`.
- NORUN is the name of a published analysis whose `curl -s H T/reports/sources/analyses/<id>/runs` answers an empty `runs`; if every published analysis has a run, skip step 3 and say so in the report.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5574/reports/new` | "New report"; under Templates "Executive briefing" is selected; three other templates and "Copy an earlier report" and "Start empty" are disabled and each reads "Later release" |
| 2 | Look at Approver and at Create report | Approver is disabled and shows "Later release"; Create report is disabled |
| 3 | Choose NORUN in step 1 | Step 2 reads "This analysis has no runs yet. Run it in Analyses, then come back."; Create report is disabled; "Needs a published analysis and one of its runs" is shown |
| 4 | Choose "Tests Pending at Discharge" in step 1 | Step 2 lists 1 or more runs, each with a data as of; the first is selected |
| 5 | Type TITLE in Title and press Create report | The address becomes `/reports/<id>/editor`; the page shows TITLE, the badge "Draft" and "1.0.0" |
| 6 | `curl -s "T/reports?search=RW%200301" H \| python3 -c "import json,sys; print(len([x for x in json.load(sys.stdin)['reports'] if x['title']=='TITLE']))"` | `1` |
| 7 | `pnpm --filter @titration/web exec vitest run src/pages/reports/NewReport.test.tsx 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed`; the count is 6 or more |
| 8 | Read the browser console messages | No error-level message since the page opened |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Reports cannot be deleted in this feature; the ones you created stay.

```sh
nothing
```
