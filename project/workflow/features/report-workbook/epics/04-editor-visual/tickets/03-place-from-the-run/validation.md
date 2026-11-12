# Validation 03 · Placing numbers, tables and figures from the run

Feature: `report-workbook` · Epic: `04-editor-visual` · Ticket: `03-place-from-the-run`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/health` prints `200`.

## Preconditions

- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `T` means `http://localhost:5562`; `A` means `tests-pending-at-discharge`, a published analysis of the stack. Type them literally in every command.
- A finished run exists and its id is RUN: read `curl -s H T/reports/sources/analyses/A/runs`; if `runs` is empty, send `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{}' T/analyses/A/runs` once (an answer 409 `run_in_progress` is fine: another validator started it) and read the list again every 15 seconds for up to 10 minutes. RUN is `runs[0].id`.
- A report of your own exists; its title is TITLE = `RW 0403 ` followed by the output of `date +%s`, and its id is RID: `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{"templateId":"executive-briefing","analysisId":"tests-pending-at-discharge","runId":"RUN","title":"TITLE"}' T/reports` answers 201 with `id`.
- NUM is the first entry of `numbers` in `curl -s H T/reports/sources/analyses/A/runs/RUN/outputs` (its `ref`, `title` and `value`); TAB is the first entry of `tables` (its `ref` and `title`).
- SID is the `id` of the first section in `curl -s H T/reports/RID`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5574/reports/RID/editor`, select "One-page summary", click in the text and type `We counted =` | The left list shows "From the run" selected, a search box with the cursor in it, and only numbers; NUM.title is among them |
| 2 | Type the first word of NUM.title and pick NUM.title | The text reads `We counted ` followed by NUM.value, dotted-underlined; the left list shows Sections again |
| 3 | Wait 3 seconds; `curl -s H T/reports/RID \| python3 -c "import json,sys; s=json.load(sys.stdin)['sections'][0]; print(s['source']); print([b['ref'] for b in s['bindings']])"` | The source holds `{{NUM.ref}}` (the real ref); the bindings list holds NUM.ref |
| 4 | Click the placed number | A strip under the paragraph with NUM.value, NUM.title, "output", "Tests Pending at Discharge", "run", "data as of" and the link "Open the analysis" |
| 5 | Click at the end of the text, type ` and 7 more =` and press Esc | The left list shows Sections; the text ends with `and 7 more =`; "7" is not underlined |
| 6 | Press Enter for a new line, press Insert › Table and pick TAB.title | A table at full width with a line under it that holds "from", TAB.ref and "data as of"; the left list shows Sections again |
| 7 | Wait 3 seconds; repeat the command of step 3 | The source holds a line `::table TAB.ref` (the real ref); the bindings hold NUM.ref and TAB.ref |
| 8 | Reload the page; read the Sections list and select "Sources" | The first row no longer reads "Empty" and counts 1 number and 1 table; Sources names "Tests Pending at Discharge" and lists the outputs of NUM and TAB |
| 9 | Press "Open the analysis" in the strip of the placed number (select "One-page summary" and click the number first) | The address is under `/analyses/tests-pending-at-discharge` |
| 10 | `pnpm --filter @titration/web exec vitest run src/pages/reports/PlaceFromTheRun.test.tsx 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed`; the count is 5 or more |
| 11 | Read the browser console messages | No error-level message since the page opened |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Reports cannot be deleted in this feature; the ones you created stay.

```sh
nothing
```
