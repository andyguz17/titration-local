# Validation 03 · The Assistant checks its page; a page that cannot be shown

Feature: `analysis-artifact` · Epic: `05-panel` · Ticket: `03-render-check`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5474` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3300/health` prints `200`.

Shell preamble for every command below (typed once per shell):

```sh
T=http://localhost:5462; A=http://localhost:3300; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

## Preconditions

- A broken page: `bash /home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/make.sh e05t03 /home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/page-broken.jsx`; note `CID`, `A1`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474/conversations/CID?analysis=A1 and wait up to 30 seconds | The body reads `This page could not be shown`, a sentence that starts `Its code stopped with an error at line`, `The calculations and their results are kept.` and a button `Ask the Assistant to fix it`; `Visual` and `Source` are still in the header |
| 2 | Press `Ask the Assistant to fix it` | The conversation shows the message `The page of this analysis could not be shown. Fix it.` and the Assistant starts working (the composer shows Stop) |
| 3 | Wait up to 300 seconds for the Assistant to finish | Without a reload, the body shows a page with the title `VAL broken` or another title, and no longer `This page could not be shown` |
| 4 | `curl -s $T/analyses/A1 "${H[@]}" \| python3 -c "import json,sys; print(json.load(sys.stdin)['revision'] > 4)"` | Prints `True` |
| 5 | Open http://localhost:5474, send `How many patients do we have, by gender? Show it as an analysis.`, wait up to 300 seconds for the Assistant to finish, then list the network requests | One request or more to an address that ends in `/resume`, and the answer is followed by the row of an analysis |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/clean.sh CID A1  # and delete in the Conversations page the one made in step 5
```
