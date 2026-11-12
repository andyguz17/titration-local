# Validation 01 · The Document view

Feature: `report-workbook` · Epic: `06-document` · Ticket: `01-document-view`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/health` prints `200`.

## Preconditions

- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `T` means `http://localhost:5562`; `A` means `tests-pending-at-discharge`, a published analysis of the stack. Type them literally in every command.
- A finished run exists and its id is RUN: read `curl -s H T/reports/sources/analyses/A/runs`; if `runs` is empty, send `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{}' T/analyses/A/runs` once (an answer 409 `run_in_progress` is fine: another validator started it) and read the list again every 15 seconds for up to 10 minutes. RUN is `runs[0].id`.
- A report of your own exists; its title is TITLE = `RW 0601 ` followed by the output of `date +%s`, and its id is RID: `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{"templateId":"executive-briefing","analysisId":"tests-pending-at-discharge","runId":"RUN","title":"TITLE"}' T/reports` answers 201 with `id`.
- NUM is the first entry of `numbers` in `curl -s H T/reports/sources/analyses/A/runs/RUN/outputs` (its `ref`, `title` and `value`); TAB is the first entry of `tables` (its `ref` and `title`).
- SID is the `id` of the first section in `curl -s H T/reports/RID`.
- The first section holds text: `curl -s -X PUT H -d '{"source":"We counted {{NUM.ref}} tests.\n\n::table TAB.ref"}' T/reports/RID/sections/SID` (real refs) answers 200.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5574/reports/RID/document` | An index "Sections" with "One-page summary", "Three findings", "Three actions", "Measurement plan", "Sources"; TITLE as the document title; "Version 1.0.0" |
| 2 | Read "One-page summary" | `We counted `, NUM.value, ` tests.`; under it a table with a source line that holds TAB.ref and "data as of" |
| 3 | In the browser, compare the width of the table's box with the width of the sentence's paragraph box | The table's box is wider |
| 4 | Read "Three findings" and "Sources" | "Three findings" shows a grey line of intent and no other text; "Sources" names "Tests Pending at Discharge" |
| 5 | Search the page text for `comment` and `Conversation` | Neither appears |
| 6 | Press "Edit" next to "Three findings" | The address becomes `/reports/RID/editor` (with or without a section parameter) and "Three findings" is the selected section |
| 7 | Open `http://localhost:5574/reports/RID` | The address becomes `/reports/RID/editor` |
| 8 | `pnpm --filter @titration/web exec vitest run src/pages/reports/ReportDocument.test.tsx 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed` |
| 9 | `grep -ci "seeded by a migration\|S6 · A viewer" docs/modules/03-report/report-workbook/brief.md; grep -c "report workbook" ROADMAP.md` (in the worktree) | `0` then `1` or more |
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
