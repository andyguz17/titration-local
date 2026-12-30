# Validation 04 · Drafts on the Playbooks page

Feature: `playbook-studio` · Epic: `02-studio-and-draft` · Ticket: `04-drafts-in-playbooks`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200`.

## Preconditions

Every titration request carries `-H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json'`; assistant requests carry `-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json'`. Shell variables, set in one shell session: `T=http://localhost:5762`, `A=http://localhost:3600`.

- Conversation K: `curl -s -X POST $A/conversations -d '{"origin":{"path":"/","label":"Start"}}'` → 201, note `id` as K.
- Analysis AN, made by the Assistant, in K: `curl -s -X POST $T/analyses/pages -d '{"title":"VALPS24 Pending tests","conversationId":"K","origin":{"kind":"assistant"}}'` → 201, note `id` as AN; `curl -s -X PUT $T/analyses/AN/page -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALPS24 Pending tests\"><Stat label=\"VALPS24 Total\" value=\"42\" /></AnalysisPage>;\n}\n","change":"First draft"}'` → 200.
- Draft D, started from AN: `curl -s -X POST $T/playbook-drafts -d '{"conversationId":"K","analysisId":"AN"}'` → 201, note `id` as D; its `name` is `VALPS24 Pending tests`.
- Other validations run at the same time and make drafts and playbooks of their own. Steps therefore compare counts with what the service answers at that moment, and look for the rows named `VALPS24 …` or reached by their id.
- A failing request is provoked with Playwright request interception (`browser_run_code_unsafe`: `page.route('**/playbook-drafts', route => route.request().method() === 'POST' ? route.fulfill({status: 500, contentType: 'application/json', body: '{}'}) : route.continue())`), removed with `page.unroute('**/playbook-drafts')` before the next step.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5774/playbooks` | The button `New playbook` is enabled; the group of filters has four options, `All`, `Installed`, `Available`, `Drafts`, each followed by a number; a search field `Search playbooks` |
| 2 | Find the row named `VALPS24 Pending tests` in the list | It shows the tag `Draft` and the line `1 analysis`; no row of a playbook without the tag `Draft` is above it |
| 3 | Press `Drafts`; then `curl -s $T/playbook-drafts \| python3 -c "import json,sys;print(len(json.load(sys.stdin)['items']))"` | Every row listed has the tag `Draft`; the row `VALPS24 Pending tests` is among them; the number on `Drafts` equals the number printed (read both again once if another validation changed it in between) |
| 4 | Press `Installed`, then `Available` | In neither is there a row named `VALPS24 Pending tests` and no row has the tag `Draft` |
| 5 | Press `All` and type `VALPS24 Pending` in `Search playbooks` | The row `VALPS24 Pending tests` is listed; every listed row's name contains `VALPS24 Pending`. Then clear the search: the other rows are back |
| 6 | Press the row `VALPS24 Pending tests` | The address is `/playbooks/drafts/D`; the row is marked current; the detail shows the heading `VALPS24 Pending tests`, a line that starts `Draft, not published · made at Northgate Health · last changed today`, the button `Continue`, the lines `Not published yet` and `Continue opens its conversation, where it is made and published.`; under `What is inside` a line `VALPS24 Pending tests` with `Analysis` and a line `Guide for the Assistant`; there is no button `Install` and no section `What it needs from your data` |
| 7 | Reload the page | The same detail at `/playbooks/drafts/D` |
| 8 | Press `Continue` | The address is `/conversations/K?playbook=D`; the panel named `Playbook` shows the title `VALPS24 Pending tests` and `Playbook · draft, not published`; under the composer the line `You are making a playbook. Nothing is published until you choose Publish.` |
| 9 | Open `http://localhost:5774/playbooks` and, with `POST **/playbook-drafts` answered 500 (intercepted), press `New playbook` | The text `The playbook could not be started. Nothing was changed; try again.` shows; the address is still under `/playbooks` |
| 10 | Remove the interception and press `New playbook` | Within 10 s the address is `/conversations/<an id>?playbook=<an id>` (note them as K3 and D3); the panel named `Playbook` has the title `New playbook` and the subtitle `Playbook · draft, not published`, and shows `No pieces yet` and `Ask for an analysis in the conversation. It shows here as the first piece.`; the thread shows `Making a new playbook`; under the composer the line `You are making a playbook. Nothing is published until you choose Publish.` |
| 11 | `curl -s $T/conversations/K3/playbook-draft` | 200; `id` is D3; `name` "New playbook"; `status` "draft"; `pieces` has exactly one entry, of kind "guide" |
| 12 | Open `http://localhost:5774/playbooks/drafts/D3` | The detail shows the heading `New playbook`, the line starting `Draft, not published · made at Northgate Health`, `Continue`, and under `What is inside` only `Guide for the Assistant` with `Always`; the current row of the list reads `New playbook`, `Guide only` and `Draft` |
| 13 | Open `http://localhost:5774/playbooks/drafts/valps24-no-such-draft` | The text `This playbook does not exist.` with the link `All playbooks` |
| 14 | `curl -s -o /dev/null -w '%{http_code}' -X DELETE $T/playbook-drafts/D` (prints `204`); open `http://localhost:5774/playbooks` and press `Drafts` | No row named `VALPS24 Pending tests`; the number on `Drafts` equals `curl -s $T/playbook-drafts` counted as in step 3 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
curl -s -X POST "${H[@]}" http://localhost:5762/playbook-drafts/delete-by-conversation -d '{"conversationIds":["K","K3"]}'
curl -s -X DELETE "${H[@]}" http://localhost:5762/analyses/AN
curl -s -X POST "${H[@]}" http://localhost:3600/conversations/delete -d '{"ids":["K","K3"]}'
```

(K, K3 and AN are replaced by the ids noted; if step 10 did not run, K3 is left out.)
