# Validation 02 · The page tools of a report

Feature: `report-assistant` · Epic: `03-assistant-writes-under-a-plan` · Ticket: `02-report-page-tools`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100. Repository commands run in /home/andres/Helios/titration/.claude/worktrees/report-assistant.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5262/health` prints `200` and `curl -s http://localhost:3100/health` answers 200 with `"configured":true`.

## Preconditions

- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `T` means `http://localhost:5262`; `S` means `http://localhost:3100`; `U` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"`; `A` means `tests-pending-at-discharge`, a published analysis of the stack. Type them literally in every command.
- A finished run exists and its id is RUN: read `curl -s H T/reports/sources/analyses/A/runs`; if `runs` is empty, send `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{}' T/analyses/A/runs` once (an answer 409 `run_in_progress` is fine) and read the list again every 15 seconds for up to 10 minutes. RUN is `runs[0].id`.
- A report of your own exists; its title is TITLE = `RA 0302 ` followed by the output of `date +%s`, and its id is RID: `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{"templateId":"executive-briefing","analysisId":"tests-pending-at-discharge","runId":"RUN","title":"TITLE"}' T/reports` answers 201 with `id`. SID is the `id` of the section titled "One-page summary" in `curl -s H T/reports/RID`.
- NUM is the first entry of `numbers` in `curl -s H T/reports/sources/analyses/A/runs/RUN/outputs` (its `ref`, `title` and `value`); TAB is the first entry of `tables` (its `ref` and `title`).
- Browser steps run in a browser you drive yourself; other validators run at the same time with their own reports. A report's text is never saved in this feature: do not reload the page unless a step says so.
- Steps that wait for the Assistant allow up to 3 minutes unless they say otherwise; wait with one timed check per step. Judge only what the step lists, never the wording around it.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web exec vitest run src/pages/reports/ReportClientTools.test.tsx 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 4 or more, no `failed` |
| 2 | Open `http://localhost:5274/reports/RID/editor`, select "One-page summary", write `RA0302 zebra crossing.` | The head reads "Unsaved changes" |
| 3 | Press Ask and send: `Quote the text of the One-page summary section exactly as it is now.` | The answer contains `RA0302 zebra crossing` |
| 4 | Send: `Replace the text of the Three actions section with exactly this sentence: RA0302 written by the Assistant.` | Before any change, a card or question asks for one confirmation (Approve plan, or Accept); "Three actions" still reads "Empty" |
| 5 | Confirm | Within 3 minutes the row "Three actions" no longer reads "Empty"; selecting it shows `RA0302 written by the Assistant.` and the head "Unsaved changes" |
| 6 | Send: `Replace the text of the Measurement plan section with exactly: Rate {{nope.missing}} here.` and confirm if asked | Within 3 minutes the answer says it could not be placed or is not an output of this run; "Measurement plan" still reads "Empty" |
| 7 | List the network requests of the page | No request with method `PUT` to an address containing `/sections/` |
| 8 | `curl -s H T/reports/RID \| grep -c "RA0302"` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
