# Validation 02 · The starters of each kind

Feature: `report-assistant` · Epic: `04-ask-about-a-selection` · Ticket: `02-starters-by-kind`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100. Repository commands run in /home/andres/Helios/titration/.claude/worktrees/report-assistant.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5262/health` prints `200` and `curl -s http://localhost:3100/health` answers 200 with `"configured":true`.

## Preconditions

- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `T` means `http://localhost:5262`; `S` means `http://localhost:3100`; `U` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"`; `A` means `tests-pending-at-discharge`, a published analysis of the stack. Type them literally in every command.
- A finished run exists and its id is RUN: read `curl -s H T/reports/sources/analyses/A/runs`; if `runs` is empty, send `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{}' T/analyses/A/runs` once (an answer 409 `run_in_progress` is fine) and read the list again every 15 seconds for up to 10 minutes. RUN is `runs[0].id`.
- A report of your own exists; its title is TITLE = `RA 0402 ` followed by the output of `date +%s`, and its id is RID: `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{"templateId":"executive-briefing","analysisId":"tests-pending-at-discharge","runId":"RUN","title":"TITLE"}' T/reports` answers 201 with `id`. SID is the `id` of the section titled "One-page summary" in `curl -s H T/reports/RID`.
- NUM is the first entry of `numbers` in `curl -s H T/reports/sources/analyses/A/runs/RUN/outputs` (its `ref`, `title` and `value`); TAB is the first entry of `tables` (its `ref` and `title`).
- Browser steps run in a browser you drive yourself; other validators run at the same time with their own reports. A report's text is never saved in this feature: do not reload the page unless a step says so.
- Steps that wait for the Assistant allow up to 3 minutes unless they say otherwise; wait with one timed check per step. Judge only what the step lists, never the wording around it.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s U "S/catalog?page=report-editor&selection=text" \| python3 -c "import sys,json; print(sorted(x['label'] for x in json.load(sys.stdin)['starters']))"` | A list that contains `Explain`, `Make it shorter` and `Rewrite` |
| 2 | The same command with `selection=report-number` | A list that contains `Explain` and `Where it comes from` |
| 3 | The same command with `selection=report-element` | A list that contains `Change it in the analysis`, `Explain` and `Replace` |
| 4 | The command of step 1 with `page=report-document` | The same list as step 1 |
| 5 | The command of step 1 with `page=analysis-editor` | A list that is not empty |
| 6 | Open `http://localhost:5274/reports/RID/editor`, select "One-page summary", choose "Source" and write `RA0402 The quick brown fox jumps over the lazy dog near the old river bank every single morning of the week. Value {{REF}} stays here.` with REF replaced by NUM.ref; choose "Visual" | The section shows both sentences and NUM.value as a placed number |
| 7 | Select the whole first sentence, press "Ask" and pick the starter "Make it shorter" | Within 3 minutes one confirmation is asked (a card or question with Approve plan or Accept); the section still holds the full first sentence |
| 8 | Confirm | Within 3 minutes the section no longer contains `every single morning of the week`; it still contains `stays here` and the placed number NUM.value; the head reads "Unsaved changes" |
| 9 | Select the placed number, press "Ask about it" and pick the starter "Explain" | Within 3 minutes an answer of at most 60 words arrives and a sources line under it contains "run" |
| 10 | `pnpm --filter @titration/assistant exec vitest run src/conversation/catalog-command.spec.ts 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
