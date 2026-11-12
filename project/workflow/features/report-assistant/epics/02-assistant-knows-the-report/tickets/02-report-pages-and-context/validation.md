# Validation 02 · The Report pages and the report as context

Feature: `report-assistant` · Epic: `02-assistant-knows-the-report` · Ticket: `02-report-pages-and-context`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100. Repository commands run in /home/andres/Helios/titration/.claude/worktrees/report-assistant.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5262/health` prints `200` and `curl -s http://localhost:3100/health` answers 200 with `"configured":true`.

## Preconditions

- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `T` means `http://localhost:5262`; `S` means `http://localhost:3100`; `U` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"`; `A` means `tests-pending-at-discharge`, a published analysis of the stack. Type them literally in every command.
- A finished run exists and its id is RUN: read `curl -s H T/reports/sources/analyses/A/runs`; if `runs` is empty, send `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{}' T/analyses/A/runs` once (an answer 409 `run_in_progress` is fine) and read the list again every 15 seconds for up to 10 minutes. RUN is `runs[0].id`.
- A report of your own exists; its title is TITLE = `RA 0202 ` followed by the output of `date +%s`, and its id is RID: `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{"templateId":"executive-briefing","analysisId":"tests-pending-at-discharge","runId":"RUN","title":"TITLE"}' T/reports` answers 201 with `id`. SID is the `id` of the section titled "One-page summary" in `curl -s H T/reports/RID`.
- NUM is the first entry of `numbers` in `curl -s H T/reports/sources/analyses/A/runs/RUN/outputs` (its `ref`, `title` and `value`); TAB is the first entry of `tables` (its `ref` and `title`).
- Browser steps run in a browser you drive yourself; other validators run at the same time with their own reports. A report's text is never saved in this feature: do not reload the page unless a step says so.
- Steps that wait for the Assistant allow up to 3 minutes unless they say otherwise; wait with one timed check per step. Judge only what the step lists, never the wording around it.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -o /dev/null -w "%{http_code} " U "S/catalog?page=report-editor"; curl -s -o /dev/null -w "%{http_code}" U "S/catalog?page=report-document"` | `200 200` |
| 2 | `curl -s S/capabilities \| grep -o 'page-report[a-z-]*' \| sort -u` | `page-report-document`, `page-report-editor` and `page-reports` |
| 3 | Open `http://localhost:5274/reports/RID/editor` and press Ask | The Conversation opens; the context chip of the composer shows TITLE |
| 4 | Send: `Which tables does the run of this report offer? List their titles.` | The answer contains TAB.title; under it a sources line is shown that contains "run" |
| 5 | Send: `Add the 30-day readmission rate to the One-page summary.` | The answer contains "not an output of this run" and "Open the analysis"; no card with "Approve plan" appears; the row "One-page summary" still reads "Empty" |
| 6 | Choose "Document" in the views line, open a new Conversation with Ask | The context chip shows TITLE |
| 7 | Open `http://localhost:5274/reports` and press Ask | The context chip does not show TITLE; it names the Reports page |
| 8 | `pnpm --filter @titration/assistant exec vitest run src/conversation/catalog-command.spec.ts 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
