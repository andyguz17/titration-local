# Validation 01 · Controls in the page and their requests

Feature: `analysis-artifact` · Epic: `06-page-controls` · Ticket: `01-controls-and-requests`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5474` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3300/health` prints `200`.

Shell preamble for every command below (typed once per shell):

```sh
T=http://localhost:5462; A=http://localhost:3300; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

## Preconditions

- Test data: `bash /home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/make.sh e06t01` prints `CID=… A1=… V1=…` (a conversation, a page analysis in it with the calculations `totals`, `echo` and `boom`, and the page of `/home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/page.jsx`). Note the three values.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474/conversations/CID?analysis=A1 and wait up to 60 seconds for `Chosen` to show `one`; note the number under `Rows` as `N`; list the network requests to addresses containing `/calculations/totals/results` | `Chosen` shows `one`; exactly one request for `totals` |
| 2 | In the page on the right, pick `two` in the control `Label`; wait up to 30 seconds | `Chosen` shows `two`; `Rows` still shows `N` |
| 3 | List the network requests made since step 1 | Exactly one POST to an address containing `/calculations/echo/results`, whose body has `"label":"two"`; none containing `/calculations/totals/results`; none to an address containing `/api/assistant` |
| 4 | Pick `one` in `Label`; wait 3 seconds; list the network requests made since step 3 | `Chosen` shows `one`; no POST to an address containing `/calculations/echo/results` |
| 5 | Press `Try again` in the part `Broken`; wait up to 30 seconds; list the network requests made since step 4 | One POST to an address containing `/calculations/boom/results` whose body has `"refresh":true`; no POST for `totals` or `echo`; `Broken` shows `This part could not be calculated.` again |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/clean.sh CID A1
```
