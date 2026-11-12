# Validation 02 · Leaving a report with unsaved changes asks first

Feature: `report-assistant` · Epic: `01-unsaved-changes` · Ticket: `02-leave-guard`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100. Repository commands run in /home/andres/Helios/titration/.claude/worktrees/report-assistant.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5262/health` prints `200` and `curl -s http://localhost:3100/health` answers 200 with `"configured":true`.

## Preconditions

- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `T` means `http://localhost:5262`; `S` means `http://localhost:3100`; `U` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"`; `A` means `tests-pending-at-discharge`, a published analysis of the stack. Type them literally in every command.
- A finished run exists and its id is RUN: read `curl -s H T/reports/sources/analyses/A/runs`; if `runs` is empty, send `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{}' T/analyses/A/runs` once (an answer 409 `run_in_progress` is fine) and read the list again every 15 seconds for up to 10 minutes. RUN is `runs[0].id`.
- A report of your own exists; its title is TITLE = `RA 0102 ` followed by the output of `date +%s`, and its id is RID: `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{"templateId":"executive-briefing","analysisId":"tests-pending-at-discharge","runId":"RUN","title":"TITLE"}' T/reports` answers 201 with `id`. SID is the `id` of the section titled "One-page summary" in `curl -s H T/reports/RID`.
- NUM is the first entry of `numbers` in `curl -s H T/reports/sources/analyses/A/runs/RUN/outputs` (its `ref`, `title` and `value`); TAB is the first entry of `tables` (its `ref` and `title`).
- Browser steps run in a browser you drive yourself; other validators run at the same time with their own reports. A report's text is never saved in this feature: do not reload the page unless a step says so.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5274/reports/RID/editor`, select "One-page summary", write `RA0102 guard me.` | The head reads "Unsaved changes" |
| 2 | Choose "Document" in the views line, then "Editor" | No question appears; the text is still there |
| 3 | Press "Reports" above the title | A question appears that mentions unsaved changes and offers one choice to stay and one to leave; the address still holds `/reports/RID` |
| 4 | Choose to stay | The Editor shows `RA0102 guard me.` |
| 5 | Press "Analyses" in the sidebar and, in the question, choose to leave | The address holds `/analyses` |
| 6 | Open `http://localhost:5274/reports/RID/editor` | "One-page summary" reads "Empty" |
| 7 | Press "Reports" above the title | No question appears; the address is `/reports` |
| 8 | `pnpm --filter @titration/web exec vitest run src/pages/reports src/pages/analyses 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed` |
| 9 | Read the browser console messages | No error-level message since the page opened |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
