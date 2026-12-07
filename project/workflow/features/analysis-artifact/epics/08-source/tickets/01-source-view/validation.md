# Validation 01 · Source: the files of an analysis

Feature: `analysis-artifact` · Epic: `08-source` · Ticket: `01-source-view`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5474` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3300/health` prints `200`.

Shell preamble for every command below (typed once per shell):

```sh
T=http://localhost:5462; A=http://localhost:3300; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

## Preconditions

- Test data: `bash /home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/make.sh e08t01` prints `CID=… A1=… V1=…` (a conversation, a page analysis in it with the calculations `totals`, `echo` and `boom`, and the page of `/home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/page.jsx`). Note the three values.
- A broken page: `bash /home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/make.sh e08t01b /home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/page-broken.jsx`; note `CID2`, `A2`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474/conversations/CID?analysis=A1, wait up to 60 seconds for `Chosen`, then press `Source` | Files `Page`, `totals · SQL`, `echo · SQL`, `boom · Python`; code with numbered lines that contains `useCalculation("totals")`; the address contains `view=source` |
| 2 | Press `totals · SQL` | The code contains `select count(*)` |
| 3 | Look for a text field, an `Edit` or an `About` in the panel on the right | None |
| 4 | Reload the page | Source is still shown, with the file `Page` |
| 5 | Press `Visual`; wait 3 seconds; list the network requests made since the reload that contain `/calculations/` | The page shows `Rows` with a number; the address has no `view=source` |
| 6 | Open http://localhost:5474/conversations/CID2?analysis=A2 and press `Source` | Files `Page`, `totals · SQL`, `echo · SQL`, `boom · Python`; the code contains `VAL broken` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/clean.sh CID A1; bash /home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/clean.sh CID2 A2
```
