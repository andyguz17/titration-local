# Validation 01 · No automatic save: section text stays as unsaved changes

Feature: `report-assistant` · Epic: `01-unsaved-changes` · Ticket: `01-no-automatic-save`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100. Repository commands run in /home/andres/Helios/titration/.claude/worktrees/report-assistant.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5262/health` prints `200` and `curl -s http://localhost:3100/health` answers 200 with `"configured":true`.

## Preconditions

- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `T` means `http://localhost:5262`; `S` means `http://localhost:3100`; `U` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"`; `A` means `tests-pending-at-discharge`, a published analysis of the stack. Type them literally in every command.
- A finished run exists and its id is RUN: read `curl -s H T/reports/sources/analyses/A/runs`; if `runs` is empty, send `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{}' T/analyses/A/runs` once (an answer 409 `run_in_progress` is fine) and read the list again every 15 seconds for up to 10 minutes. RUN is `runs[0].id`.
- A report of your own exists; its title is TITLE = `RA 0101 ` followed by the output of `date +%s`, and its id is RID: `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{"templateId":"executive-briefing","analysisId":"tests-pending-at-discharge","runId":"RUN","title":"TITLE"}' T/reports` answers 201 with `id`. SID is the `id` of the section titled "One-page summary" in `curl -s H T/reports/RID`.
- NUM is the first entry of `numbers` in `curl -s H T/reports/sources/analyses/A/runs/RUN/outputs` (its `ref`, `title` and `value`); TAB is the first entry of `tables` (its `ref` and `title`).
- Browser steps run in a browser you drive yourself; other validators run at the same time with their own reports. A report's text is never saved in this feature: do not reload the page unless a step says so.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5274/reports/RID/editor`, select "One-page summary", start writing in it (press "Write it" if the section offers it) and type `RA0101 first sentence.` | Within 2 seconds the head of the section reads "Unsaved changes" |
| 2 | Read the head of the page | "Save version" is disabled and reads "Later"; no control named "Save" is enabled; the page shows neither "Saving" nor "Saved" |
| 3 | Wait 10 seconds, then list the network requests of the page | No request with method `PUT` to an address containing `/sections/` |
| 4 | Select "Three findings", write `RA0101 second sentence.`, then select "One-page summary" again | "One-page summary" shows `RA0101 first sentence.`; neither of the two rows reads "Empty" |
| 5 | Choose "Source" in the Visual \| Source control, then "Visual" again | The text `RA0101 first sentence.` is shown in both |
| 6 | Choose "Document" in the views line | The Document shows `RA0101 first sentence.` and `RA0101 second sentence.` |
| 7 | Choose "Editor" | Both sections still hold their sentence and "Unsaved changes" |
| 8 | `curl -s H T/reports/RID \| grep -c "RA0101"` | `0` |
| 9 | Reload the page (if the browser asks whether to leave, accept) and read the Sections list | "One-page summary" and "Three findings" read "Empty" |
| 10 | `pnpm --filter @titration/web exec vitest run src/pages/reports src/stores/reports.test.ts 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
