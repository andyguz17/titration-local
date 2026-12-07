# Validation 01 · The panel, its header and the row

Feature: `analysis-artifact` · Epic: `05-panel` · Ticket: `01-panel-open-close`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5474` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3300/health` prints `200`.

Shell preamble for every command below (typed once per shell):

```sh
T=http://localhost:5462; A=http://localhost:3300; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

## Preconditions

- Test data: `bash /home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/make.sh e05t01` prints `CID=… A1=… V1=…` (a conversation, a page analysis in it with the calculations `totals`, `echo` and `boom`, and the page of `/home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/page.jsx`). Note the three values.
- A second analysis from a playbook: `bash /home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/make.sh e05t01p /home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/page.jsx '{"kind":"playbook","name":"Tests Pending at Discharge"}'`; note its values as `CID2`, `A2`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474/conversations/CID?analysis=A1 | On the right: the title `VAL e05t01`, the line `Analysis · draft, not saved yet · made by the Assistant, no playbook`, the buttons `Visual`, `Source`, `Save to Library`, `More` and `Close` |
| 2 | Look at `Save to Library` and `More` | Both are disabled; their hints read `Saving arrives with the Library.` and `Nothing here yet.` |
| 3 | Open http://localhost:5474/conversations/CID2?analysis=A2 | The line under the title ends `from the playbook Tests Pending at Discharge` |
| 4 | Press `Close` | The address is `/conversations/CID2` with no `analysis`; nothing is shown on the right and the conversation spans the page |
| 5 | Go back in the browser | The analysis `VAL e05t01p` is on the right again |
| 6 | Open http://localhost:5474/conversations/CID?analysis=A2 and then http://localhost:5474/conversations/CID?analysis=00000000-0000-0000-0000-000000000000 | Both show `This analysis does not exist.` on the right |
| 7 | Open http://localhost:5474, type `How many patients do we have, by gender? Show it as an analysis.` and send it. Wait up to 120 seconds | A panel opens on the right by itself while the Assistant is still working |
| 8 | Wait up to 300 seconds for the Assistant to finish | Its answer ends with a row that carries a title and the line `Analysis · open on the right`; the panel's title is the same title |
| 9 | Press `Close`, then click that row | After Close the row's line reads `Analysis`; after the click the analysis is open again and the line reads `Analysis · open on the right` |
| 10 | Open http://localhost:5474/conversations, open the conversation just made from the list | The answer still ends with the row; clicking it opens the analysis |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/clean.sh CID A1; bash /home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/clean.sh CID2 A2  # and delete in the Conversations page the one made in step 7
```
