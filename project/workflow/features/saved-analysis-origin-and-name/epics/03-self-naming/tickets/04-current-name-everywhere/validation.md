# Validation 04 · The current name everywhere

Feature: `saved-analysis-origin-and-name` · Epic: `03-self-naming` · Ticket: `04-current-name-everywhere`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' http://localhost:5962/playbooks` prints `200`.

## Preconditions

- The Organization holds data (the orchestrator loaded the sample) and the Assistant answers (the orchestrator probed it).
- `sh` lines use: `T=http://localhost:5962; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'Content-Type: application/json'); TS=$(date +%s)`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5974, start a new Conversation, type `How many patients are there by gender? Make it an analysis.` and send; wait until the answer ends (10 minutes at most). Note the header's title as `T1` and the top bar's Conversation name as `CN` | An analysis shows; the Conversation holds a row that points at the analysis and shows `T1` |
| 2 | `sh` take the analysis `id` from `curl -s "$T/analyses?conversationId=<the Conversation's id from the address bar>" "${H[@]}"`; `curl -s -w ' %{http_code}\n' -X PUT $T/analyses/<id>/title "${H[@]}" -d '{"title":"Validation name '$TS'","setBy":"person"}' \| tail -c 5` | ` 200` |
| 3 | Reload the page; read the header's title, the row of the Conversation that points at the analysis, and the top bar | The header and the row show `Validation name <TS>`; the row does not show `T1`; the top bar still shows `CN` |
| 4 | Press Save to Library; when it shows Saved, go to Library | A row named `Validation name <TS>`; no row named `T1` for this analysis |
| 5 | Open that row; press the control that creates a report from the analysis and wait until the report shows; `sh` `curl -s -w ' %{http_code}\n' -X PUT $T/analyses/<id>/title "${H[@]}" -d '{"title":"Validation name '$TS' b","setBy":"person"}' \| tail -c 5`; reload | ` 200`; wherever the report names its analysis it reads `Validation name <TS> b` |
| 6 | `sh` `curl -s -w ' %{http_code}\n' -X PUT $T/analyses/<id>/title "${H[@]}" -d '{"title":"x","setBy":"assistant"}' \| tail -c 5` | ` 409` |
| 7 | Check the browser console messages | No error-level message since step 1 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only: in the Library, select the analysis and the report of this run and delete them; in the Conversations list, delete the Conversation of step 1.

```sh
nothing
```
