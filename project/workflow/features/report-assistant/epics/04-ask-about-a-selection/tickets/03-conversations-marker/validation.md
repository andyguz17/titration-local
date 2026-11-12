# Validation 03 · The conversations marker on sections

Feature: `report-assistant` · Epic: `04-ask-about-a-selection` · Ticket: `03-conversations-marker`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100. Repository commands run in /home/andres/Helios/titration/.claude/worktrees/report-assistant.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5262/health` prints `200` and `curl -s http://localhost:3100/health` answers 200 with `"configured":true`.

## Preconditions

- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `T` means `http://localhost:5262`; `S` means `http://localhost:3100`; `U` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"`; `A` means `tests-pending-at-discharge`, a published analysis of the stack. Type them literally in every command.
- A finished run exists and its id is RUN: read `curl -s H T/reports/sources/analyses/A/runs`; if `runs` is empty, send `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{}' T/analyses/A/runs` once (an answer 409 `run_in_progress` is fine) and read the list again every 15 seconds for up to 10 minutes. RUN is `runs[0].id`.
- A report of your own exists; its title is TITLE = `RA 0403 ` followed by the output of `date +%s`, and its id is RID: `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{"templateId":"executive-briefing","analysisId":"tests-pending-at-discharge","runId":"RUN","title":"TITLE"}' T/reports` answers 201 with `id`. SID is the `id` of the section titled "One-page summary" in `curl -s H T/reports/RID`.
- NUM is the first entry of `numbers` in `curl -s H T/reports/sources/analyses/A/runs/RUN/outputs` (its `ref`, `title` and `value`); TAB is the first entry of `tables` (its `ref` and `title`).
- Browser steps run in a browser you drive yourself; other validators run at the same time with their own reports. A report's text is never saved in this feature: do not reload the page unless a step says so.
- Steps that wait for the Assistant allow up to 3 minutes unless they say otherwise; wait with one timed check per step. Judge only what the step lists, never the wording around it.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5274/reports/RID/editor`, select "Three findings", write `RA0403 kappa lambda mu nu.`, select the words `kappa lambda` and press "Ask" | The Conversation opens with the chip "Selected text" |
| 2 | Send: `Answer with the single word yes.` and wait for the answer | An answer arrives within 3 minutes |
| 3 | Read the Sections list | The row "Three findings" shows the marker with `1`; the rows "One-page summary", "Three actions" and "Measurement plan" show no marker |
| 4 | Select the words `mu nu`, press "Ask", send `Answer with the single word no.` and wait for the answer | The row "Three findings" shows the marker with `2` |
| 5 | Choose "Document" in the views line | The title "Three findings" has the marker with `2` next to it; the other titles have none |
| 6 | Press that marker | A list of Conversations opens with a group that names "Three findings" and holds 2 entries |
| 7 | Reload the page (if the browser asks whether to leave, accept) and read the Sections list in the Editor | The row "Three findings" shows the marker with `2` |
| 8 | `pnpm --filter @titration/web exec vitest run src/pages/analyses/AnalysisConversationMarker.test.tsx src/pages/reports 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
