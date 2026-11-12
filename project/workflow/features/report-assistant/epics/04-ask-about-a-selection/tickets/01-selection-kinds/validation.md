# Validation 01 · The Report selection kinds

Feature: `report-assistant` · Epic: `04-ask-about-a-selection` · Ticket: `01-selection-kinds`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100. Repository commands run in /home/andres/Helios/titration/.claude/worktrees/report-assistant.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5262/health` prints `200` and `curl -s http://localhost:3100/health` answers 200 with `"configured":true`.

## Preconditions

- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `T` means `http://localhost:5262`; `S` means `http://localhost:3100`; `U` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"`; `A` means `tests-pending-at-discharge`, a published analysis of the stack. Type them literally in every command.
- A finished run exists and its id is RUN: read `curl -s H T/reports/sources/analyses/A/runs`; if `runs` is empty, send `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{}' T/analyses/A/runs` once (an answer 409 `run_in_progress` is fine) and read the list again every 15 seconds for up to 10 minutes. RUN is `runs[0].id`.
- A report of your own exists; its title is TITLE = `RA 0401 ` followed by the output of `date +%s`, and its id is RID: `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{"templateId":"executive-briefing","analysisId":"tests-pending-at-discharge","runId":"RUN","title":"TITLE"}' T/reports` answers 201 with `id`. SID is the `id` of the section titled "One-page summary" in `curl -s H T/reports/RID`.
- NUM is the first entry of `numbers` in `curl -s H T/reports/sources/analyses/A/runs/RUN/outputs` (its `ref`, `title` and `value`); TAB is the first entry of `tables` (its `ref` and `title`).
- Browser steps run in a browser you drive yourself; other validators run at the same time with their own reports. A report's text is never saved in this feature: do not reload the page unless a step says so.
- Steps that wait for the Assistant allow up to 3 minutes unless they say otherwise; wait with one timed check per step. Judge only what the step lists, never the wording around it.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5274/reports/RID/editor`, select "One-page summary", choose "Source" and write `RA0401 alpha beta gamma delta. Value {{REF}} here.` with REF replaced by NUM.ref; choose "Visual" | The section shows the sentence and NUM.value as a placed number |
| 2 | Select the words `alpha beta gamma` with the mouse | A bar appears with "Ask"; it has no "Comment" |
| 3 | Press "Ask" | The Conversation opens; the composer chip reads "Selected text"; the Conversation reads "Ask about the selected text" and "Answers stay here." |
| 4 | Send: `Answer with the single word yes.` and wait for the answer | An answer arrives within 3 minutes |
| 5 | `curl -s U S/conversations \| python3 -c "import sys,json; d=json.load(sys.stdin); c=d.get('conversations', d); print([x['selection']['kind'] for x in c if x.get('selection') and x['selection'].get('id')=='SID'])"` with SID replaced | A list that contains `text` |
| 6 | Select the placed number NUM.value and press "Ask about it" on the strip under the paragraph | A Conversation opens whose composer chip contains NUM.value |
| 7 | Choose "Document" in the views line and select the words `alpha beta gamma` there | The bar with "Ask" appears |
| 8 | `pnpm --filter @titration/web exec vitest run src/pages/reports src/shell/SelectionBar.test.tsx 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
