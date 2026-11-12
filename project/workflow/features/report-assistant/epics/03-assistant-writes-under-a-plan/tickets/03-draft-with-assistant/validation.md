# Validation 03 · Draft with assistant and the section being written

Feature: `report-assistant` · Epic: `03-assistant-writes-under-a-plan` · Ticket: `03-draft-with-assistant`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100. Repository commands run in /home/andres/Helios/titration/.claude/worktrees/report-assistant.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5262/health` prints `200` and `curl -s http://localhost:3100/health` answers 200 with `"configured":true`.

## Preconditions

- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `T` means `http://localhost:5262`; `S` means `http://localhost:3100`; `U` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"`; `A` means `tests-pending-at-discharge`, a published analysis of the stack. Type them literally in every command.
- A finished run exists and its id is RUN: read `curl -s H T/reports/sources/analyses/A/runs`; if `runs` is empty, send `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{}' T/analyses/A/runs` once (an answer 409 `run_in_progress` is fine) and read the list again every 15 seconds for up to 10 minutes. RUN is `runs[0].id`.
- A report of your own exists; its title is TITLE = `RA 0303 ` followed by the output of `date +%s`, and its id is RID: `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{"templateId":"executive-briefing","analysisId":"tests-pending-at-discharge","runId":"RUN","title":"TITLE"}' T/reports` answers 201 with `id`. SID is the `id` of the section titled "One-page summary" in `curl -s H T/reports/RID`.
- NUM is the first entry of `numbers` in `curl -s H T/reports/sources/analyses/A/runs/RUN/outputs` (its `ref`, `title` and `value`); TAB is the first entry of `tables` (its `ref` and `title`).
- Browser steps run in a browser you drive yourself; other validators run at the same time with their own reports. A report's text is never saved in this feature: do not reload the page unless a step says so.
- A second report of your own exists the same way, with the title `RA 0303b ` followed by the output of `date +%s`; its id is RID2.
- Steps that wait for the Assistant allow up to 3 minutes unless they say otherwise; wait with one timed check per step. Judge only what the step lists, never the wording around it.
- Steps that wait for a Plan allow up to 10 minutes; check every 10 seconds with one timed check per step.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5274/reports/RID/editor` and select "One-page summary" | "Draft with assistant" is enabled and has no "Later"; "Ask to add", "Add section" and "Save version" are disabled with "Later" |
| 2 | Press "Draft with assistant" | Within 3 minutes the Conversation shows a card titled "Plan" with 2 to 8 steps, at least one of them showing "Section 1", the text "Nothing changes until you approve.", and the buttons "Reject" and "Approve plan"; the four section rows still read "Empty" |
| 3 | Press "Approve plan" and watch the Sections list | Within 2 minutes one section row reads "Writing · step" followed by a number and "of the Plan"; the composer shows a Stop control |
| 4 | Wait until the Plan card shows every step done | Within 10 minutes; "One-page summary" no longer reads "Empty" |
| 5 | Select "One-page summary" | Its head reads "Unsaved changes"; its text holds at least one placed number (dotted underline) and the value of one entry of `numbers` of the run appears in it |
| 6 | Read the end of the Conversation | An answer follows the card and a sources line under it contains "run"; no button "Accept" is anywhere in the Conversation |
| 7 | `curl -s H T/reports/RID \| python3 -c "import sys,json; print(sum(len(s.get('source') or '') for s in json.load(sys.stdin)['sections'] if s.get('kind') != 'appendix' and s.get('kind') != 'Appendix'))"` | `0` |
| 8 | Open `http://localhost:5274/reports/RID2/editor` (if the browser asks whether to leave, accept), press "Draft with assistant", then "Approve plan" when the card shows it; as soon as a row reads "Writing · step", press Stop in the composer | The card reads "Stopped after step" followed by two numbers, and shows "Continue" |
| 9 | Press "Continue" | No "Approve plan" button appears again; within 2 minutes a row reads "Writing · step" or the card shows one more step done |
| 10 | Read the browser console messages | No error-level message since the page opened |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
