# Validation 02 · The page, filled as its calculations answer

Feature: `analysis-artifact` · Epic: `05-panel` · Ticket: `02-live-fill`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5474` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3300/health` prints `200`.

Shell preamble for every command below (typed once per shell):

```sh
T=http://localhost:5462; A=http://localhost:3300; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

## Preconditions

- Test data: `bash /home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/make.sh e05t02` prints `CID=… A1=… V1=…` (a conversation, a page analysis in it with the calculations `totals`, `echo` and `boom`, and the page of `/home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/page.jsx`). Note the three values.
- An analysis with no page: `curl -s -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VAL e05t02 empty","conversationId":"CID","origin":{"kind":"assistant"}}'` with the real `CID`; note its `id` as `A0`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474/conversations/CID?analysis=A1 and wait up to 60 seconds for the text `Chosen` | Inside the page on the right: `VAL page`, `A page made for a check.`, `Rows` with a number, `Chosen` with `one` |
| 2 | Read the parts `Broken` and `Absent` | `Broken` shows `This part could not be calculated.` followed by text that starts with `Code failed`, and a button `Try again`; `Absent` shows `Not calculated` |
| 3 | Read the line under the header | `Data as of ` followed by a date and a time in the form `2026-11-24 09:15` |
| 4 | Wait 5 seconds, then list the network requests of the last 4 seconds | None to an address containing `calculation-results` |
| 5 | Open http://localhost:5474/conversations/CID?analysis=A0 | The body reads `The page is not written yet.` |
| 6 | Open http://localhost:5474, send `Show me the encounters per month as an analysis`, and wait up to 120 seconds for the text `Being made` | `Being made` is shown beside the title of a panel on the right |
| 7 | While `Being made` is shown, press the composer's Stop | Within 15 seconds the header shows `Not finished` and the conversation shows `Stopped` |
| 8 | Open http://localhost:5474, send `How many patients do we have, by gender? Show it as an analysis.`, wait up to 120 seconds for `Being made`, then up to 300 seconds for it to go away | After it goes away the panel shows a page with a title and at least one number, and neither `Being made` nor `Not finished` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/clean.sh CID A1; curl -s -o /dev/null -X DELETE $T/analyses/A0 "${H[@]}"  # and delete in the Conversations page the two made in steps 6 and 8
```
