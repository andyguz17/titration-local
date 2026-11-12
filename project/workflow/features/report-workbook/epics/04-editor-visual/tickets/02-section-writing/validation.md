# Validation 02 · Writing a section in Visual, saved as the person writes

Feature: `report-workbook` · Epic: `04-editor-visual` · Ticket: `02-section-writing`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/health` prints `200`.

## Preconditions

- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `T` means `http://localhost:5562`; `A` means `tests-pending-at-discharge`, a published analysis of the stack. Type them literally in every command.
- A finished run exists and its id is RUN: read `curl -s H T/reports/sources/analyses/A/runs`; if `runs` is empty, send `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{}' T/analyses/A/runs` once (an answer 409 `run_in_progress` is fine: another validator started it) and read the list again every 15 seconds for up to 10 minutes. RUN is `runs[0].id`.
- A report of your own exists; its title is TITLE = `RW 0402 ` followed by the output of `date +%s`, and its id is RID: `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{"templateId":"executive-briefing","analysisId":"tests-pending-at-discharge","runId":"RUN","title":"TITLE"}' T/reports` answers 201 with `id`.
- SID is the `id` of the first section in `curl -s H T/reports/RID`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5574/reports/RID/editor`, select "One-page summary" and press "Write it" (or click in the text) | A cursor in the text; a toolbar with Paragraph, B, I, two list buttons, link, and "Insert" with Number, Table, Figure and a disabled "Key numbers" that reads "Later" |
| 2 | Type `Results came back late.` then select the word `late` and press B | "late" is bold |
| 3 | Wait 3 seconds | The section head reads "Saved"; the row "One-page summary" no longer reads "Empty" |
| 4 | `curl -s H T/reports/RID \| python3 -c "import json,sys; print(json.load(sys.stdin)['sections'][0]['source'])"` | A line `Results came back **late**.` |
| 5 | Reload the page and select "One-page summary" | The sentence with "late" in bold |
| 6 | Add a new line, choose a heading in the Paragraph control, type `Next`, and within one second choose "Document" in the views, then "Editor" | The heading "Next" is in the section |
| 7 | Wait 3 seconds; repeat step 4 | The source holds a heading line with `Next` |
| 8 | `pnpm --filter @titration/web exec vitest run src/pages/reports/SectionWriting.test.tsx 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed`; the count is 3 or more |
| 9 | `pnpm --filter @helios/ui test 2>&1 \| grep -E 'Tests +[0-9]+ (passed\|failed)\|failed' \| tail -3` | A `Tests` line with `passed` and no `failed` |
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
