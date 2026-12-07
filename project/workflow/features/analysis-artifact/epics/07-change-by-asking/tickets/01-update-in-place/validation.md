# Validation 01 · Changing the open analysis in place

Feature: `analysis-artifact` · Epic: `07-change-by-asking` · Ticket: `01-update-in-place`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5474` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3300/health` prints `200`.

Shell preamble for every command below (typed once per shell):

```sh
T=http://localhost:5462; A=http://localhost:3300; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

## Preconditions

- None. The steps make their own conversation.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474, send `How many patients do we have, by gender? Show it as an analysis.`, and wait up to 300 seconds for the Assistant to finish; note from the address the conversation id as `C1` and the `analysis` id as `A1` | A page is shown on the right with at least one number or chart; the address has `analysis=` |
| 2 | `curl -s $T/analyses/A1 "${H[@]}" \| python3 -c "import json,sys; d=json.load(sys.stdin); print(d['revision'], len(d['calculations']))"`; note the two numbers as `R1` and `K1` | Two numbers |
| 3 | With the analysis open, send `Add the number of patients by year of birth to this analysis.` and wait up to 120 seconds for the text `Updating` | `Updating` is shown beside the title; the panel is still open on the same title |
| 4 | Wait up to 300 seconds for `Updating` to go away | The page shows what it showed in step 1 and a further part whose label or title carries `New`; the newest answer ends with a row carrying the same title |
| 5 | `curl -s "$T/analyses?conversationId=C1" "${H[@]}" \| python3 -c "import json,sys; print(len(json.load(sys.stdin)))"`; then the command of step 2 | Prints `1`; then a revision higher than `R1` and a count of calculations of `K1` or more |
| 6 | Press `Close`, then click the row of the analysis | The page is shown and no part carries `New` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -o /dev/null -X POST $A/conversations/delete "${H[@]}" -d '{"ids":["C1"]}'
```
