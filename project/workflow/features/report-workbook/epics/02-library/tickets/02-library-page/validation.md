# Validation 02 · The library page in every state

Feature: `report-workbook` · Epic: `02-library` · Ticket: `02-library-page`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/health` prints `200`.

## Preconditions

- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `T` means `http://localhost:5562`; `A` means `tests-pending-at-discharge`, a published analysis of the stack. Type them literally in every command.
- A finished run exists and its id is RUN: read `curl -s H T/reports/sources/analyses/A/runs`; if `runs` is empty, send `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{}' T/analyses/A/runs` once (an answer 409 `run_in_progress` is fine: another validator started it) and read the list again every 15 seconds for up to 10 minutes. RUN is `runs[0].id`.
- A report of your own exists; its title is TITLE = `RW 0202 ` followed by the output of `date +%s`, and its id is RID: `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{"templateId":"executive-briefing","analysisId":"tests-pending-at-discharge","runId":"RUN","title":"TITLE"}' T/reports` answers 201 with `id`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5574/reports` in the browser | The title "Reports"; a filter with All, Draft, In review, Approved, Published; a search box; the button "New report" |
| 2 | Type TITLE in the search box | Exactly one row; it shows TITLE, "Executive briefing · 4 sections empty", the badge "Draft", "1.0.0", a data as of date, "—" in the Approver column |
| 3 | Choose "In review" in the filter | No row; a line says no report matches; the search box still holds TITLE |
| 4 | Choose "Draft"; clear the search and type the lower-case form of the last word pair of TITLE (`rw 0202`) | The row with TITLE is listed |
| 5 | Select that row | The address becomes `/reports/RID/editor` |
| 6 | Go back to `/reports` and press "New report" | The address becomes `/reports/new` |
| 7 | `pnpm --filter @titration/web exec vitest run src/pages/reports/ReportsLanding.states.test.tsx 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed`; the count is 5 or more |
| 8 | `pnpm --filter @titration/web exec vitest run src/pages/reports/ReportsPages.dark.test.tsx 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed` |
| 9 | `grep -c "No reports yet" apps/web/src/pages/reports/*.tsx \| grep -vc ":0"` | `1` or more |
| 10 | Read the browser console messages | No error-level message since the page opened |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Reports cannot be deleted in this feature; the ones you created stay.

```sh
nothing
```
