# Validation 02 · The Source view of a section

Feature: `report-workbook` · Epic: `05-source` · Ticket: `02-source-view`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/health` prints `200`.

## Preconditions

- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `T` means `http://localhost:5562`; `A` means `tests-pending-at-discharge`, a published analysis of the stack. Type them literally in every command.
- A finished run exists and its id is RUN: read `curl -s H T/reports/sources/analyses/A/runs`; if `runs` is empty, send `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{}' T/analyses/A/runs` once (an answer 409 `run_in_progress` is fine: another validator started it) and read the list again every 15 seconds for up to 10 minutes. RUN is `runs[0].id`.
- A report of your own exists; its title is TITLE = `RW 0502 ` followed by the output of `date +%s`, and its id is RID: `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{"templateId":"executive-briefing","analysisId":"tests-pending-at-discharge","runId":"RUN","title":"TITLE"}' T/reports` answers 201 with `id`.
- NUM is the first entry of `numbers` in `curl -s H T/reports/sources/analyses/A/runs/RUN/outputs` (its `ref`, `title` and `value`); TAB is the first entry of `tables` (its `ref` and `title`).
- SID is the `id` of the first section in `curl -s H T/reports/RID`.
- The first section holds text: `curl -s -X PUT H -d '{"source":"We counted {{NUM.ref}} tests.\n\n::table TAB.ref"}' T/reports/RID/sections/SID` (real refs) answers 200.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5574/reports/RID/editor`, select "One-page summary" | The sentence with NUM.value underlined, and a table under it |
| 2 | Choose "Source" in the section head | The text `We counted `, a token that reads `{{NUM.ref}}` (the real ref), ` tests.` and a line that starts `::table` with TAB.ref; a muted line that starts "Numbers sit in braces" |
| 3 | Change the word `tests` to `results`, wait 3 seconds, choose "Visual" | The sentence ends with `results.`; NUM.value is still underlined; the table is still there |
| 4 | Choose "Source", put the cursor on a new empty line at the end, press Insert › Figure and pick the first figure (if the run has no figure, use Insert › Table and TAB.title) | A new line that starts `::figure` (or `::table`) at the end; the left list shows Sections |
| 5 | Delete the first `::table` line, wait 3 seconds, then `curl -s H T/reports/RID \| python3 -c "import json,sys; s=json.load(sys.stdin)['sections'][0]; print(s['source'].count('::table TAB.ref'))"` (real ref) | `0` when a figure was inserted in step 4, `1` when a table was |
| 6 | Type ` {{nothing.here}}` at the end of the sentence and wait 3 seconds | "Could not save: nothing.here is not in this run"; the token is marked; the rest of the text is unchanged |
| 7 | Delete `{{nothing.here}}` and wait 3 seconds | "Saved" |
| 8 | `pnpm --filter @titration/web exec vitest run src/pages/reports/SourceView.test.tsx 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed`; the count is 4 or more |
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
