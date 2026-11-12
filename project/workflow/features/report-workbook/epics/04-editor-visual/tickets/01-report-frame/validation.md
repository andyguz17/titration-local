# Validation 01 · The report frame and the Sections list

Feature: `report-workbook` · Epic: `04-editor-visual` · Ticket: `01-report-frame`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/health` prints `200`.

## Preconditions

- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `T` means `http://localhost:5562`; `A` means `tests-pending-at-discharge`, a published analysis of the stack. Type them literally in every command.
- A finished run exists and its id is RUN: read `curl -s H T/reports/sources/analyses/A/runs`; if `runs` is empty, send `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{}' T/analyses/A/runs` once (an answer 409 `run_in_progress` is fine: another validator started it) and read the list again every 15 seconds for up to 10 minutes. RUN is `runs[0].id`.
- A report of your own exists; its title is TITLE = `RW 0401 ` followed by the output of `date +%s`, and its id is RID: `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{"templateId":"executive-briefing","analysisId":"tests-pending-at-discharge","runId":"RUN","title":"TITLE"}' T/reports` answers 201 with `id`.
- NUM is the first entry of `numbers` in `curl -s H T/reports/sources/analyses/A/runs/RUN/outputs` (its `ref`, `title` and `value`); TAB is the first entry of `tables` (its `ref` and `title`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5574/reports/RID/editor` | TITLE, the badge "Draft", "1.0.0"; a line that starts "Numbers from Tests Pending at Discharge" and holds "run" and "data as of" |
| 2 | Read the views and the head | Editor and Document are enabled; Comments, History, Save version and Send for review are disabled and each reads "Later" |
| 3 | Read the Sections list | "One-page summary", "Three findings", "Three actions", "Measurement plan", each with "Empty", and "Sources"; "Add section" and "Ask to add" are disabled with "Later" |
| 4 | Select "Three findings" | The right side shows "Three findings", a grey line with the template's intent, the control Visual | Source, and "Draft with assistant" disabled with "Later" |
| 5 | Choose "From the run" in the list control | Groups "Numbers", "Tables" and "Figures"; NUM.title is listed with NUM.value; a search box is above the list |
| 6 | Type the first word of NUM.title in that search box | NUM.title is still listed and the list is shorter or equal |
| 7 | Press the analysis name in the views line | The address becomes `/analyses/tests-pending-at-discharge` or a view under it |
| 8 | `pnpm --filter @titration/web exec vitest run src/pages/reports/ReportFrame.test.tsx 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed` |
| 9 | Read the browser console messages | No error-level message since the page opened |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Reports cannot be deleted in this feature; the ones you created stay.

```sh
nothing
```
