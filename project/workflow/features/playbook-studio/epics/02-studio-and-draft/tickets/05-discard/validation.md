# Validation 05 · Discard a draft

Feature: `playbook-studio` · Epic: `02-studio-and-draft` · Ticket: `05-discard`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200`.

## Preconditions

Every titration request carries `-H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json'`; assistant requests carry `-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json'`. Shell variables, set in one shell session: `T=http://localhost:5762`, `A=http://localhost:3600`.

- Conversations K and K2: `curl -s -X POST $A/conversations -d '{"origin":{"path":"/","label":"Start"}}'` twice → 201 each, note the `id` values as K and K2.
- Analysis AN, made by the Assistant, in K: `curl -s -X POST $T/analyses/pages -d '{"title":"VALPS25 Pending tests","conversationId":"K","origin":{"kind":"assistant"}}'` → 201, note `id` as AN; `curl -s -X PUT $T/analyses/AN/page -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALPS25 Pending tests\"><Stat label=\"VALPS25 Total\" value=\"42\" /></AnalysisPage>;\n}\n","change":"First draft"}'` → 200.
- Draft D in K, started from AN: `curl -s -X POST $T/playbook-drafts -d '{"conversationId":"K","analysisId":"AN"}'` → 201, note `id` as D.
- Draft D2 in K2, started from nothing: `curl -s -X POST $T/playbook-drafts -d '{"conversationId":"K2"}'` → 201, note `id` as D2.
- Browser steps read the page's visible texts, roles and accessible names.
- A failing discard is provoked with Playwright request interception (`browser_run_code_unsafe`: `page.route('**/playbook-drafts/D', route => route.request().method() === 'DELETE' ? route.fulfill({status: 500, contentType: 'application/json', body: '{}'}) : route.continue())`, D replaced by the id), removed with `page.unroute('**/playbook-drafts/D')` before the next step.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5774/conversations/K?playbook=D` | The panel named `Playbook` shows `VALPS25 Pending tests`; in its header a button named `Discard this playbook` comes directly before the button `Close`; no text `Discard this playbook?` is shown |
| 2 | Press each of `About` and `Source` that is enabled, reading the header each time; then press `Page` | In every view the button `Discard this playbook` is in the header before `Close` |
| 3 | Press `Discard this playbook` | Under the header a group named `Discard this playbook` shows the texts `Discard this playbook?` and `The Guide and the working notes are deleted. The analyses and reports stay in this conversation.` and the buttons `Cancel` and `Discard`; the header and the body of the panel are still shown; the page has no element with the role `dialog` or `alertdialog` |
| 4 | Press `Cancel`; then `curl -s -o /dev/null -w '%{http_code}' $T/playbook-drafts/D` | The texts of step 3 are gone; the panel `Playbook` is as in step 1; the request prints `200` |
| 5 | With `DELETE **/playbook-drafts/D` answered 500 (intercepted), press `Discard this playbook`, then `Discard`; then `curl -s -o /dev/null -w '%{http_code}' $T/playbook-drafts/D` | The texts `Could not discard` and `Nothing was deleted. The draft is as you left it.` show with the buttons `Cancel` and `Try again`; the panel `Playbook` is still there; the request prints `200` |
| 6 | Remove the interception and press `Try again` | Within 10 s: the address is `/conversations/K?analysis=AN` with no `playbook`; the panel named `Analysis` shows `VALPS25 Pending tests` and its header has `Save as playbook`; no panel named `Playbook`; no text `You are making a playbook` under the composer; no text `Making a playbook from VALPS25 Pending tests` in the thread |
| 7 | `curl -s -o /dev/null -w '%{http_code}\n' $T/playbook-drafts/D`; `curl -s -o /dev/null -w '%{http_code}\n' $T/conversations/K/playbook-draft`; `curl -s -o /dev/null -w '%{http_code}\n' $T/analyses/AN` | `404`, `404`, `200` (the analysis stays) |
| 8 | Open `http://localhost:5774/playbooks` and press `Drafts` | No row named `VALPS25 Pending tests` |
| 9 | Open `http://localhost:5774/conversations/K2?playbook=D2`, press `Discard this playbook`, then `Discard` | Within 10 s: the address is `/conversations/K2` with no `playbook` and no `analysis`; no panel named `Playbook` or `Analysis`; no text `You are making a playbook` under the composer; no text `Making a new playbook` in the thread |
| 10 | `curl -s -o /dev/null -w '%{http_code}\n' $T/conversations/K2/playbook-draft`; then reload `http://localhost:5774/conversations/K2` | `404`; after the reload the address stays `/conversations/K2` and no panel `Playbook` shows |
| 11 | Open `http://localhost:5774/conversations/K?analysis=AN` and press `Save as playbook`; when the panel `Playbook` shows, read its header | A new draft is open (the address has `playbook=<an id other than D>`) and its header has the button `Discard this playbook` (the conversation can make a playbook again) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
curl -s -X POST "${H[@]}" http://localhost:5762/playbook-drafts/delete-by-conversation -d '{"conversationIds":["K","K2"]}'
curl -s -X DELETE "${H[@]}" http://localhost:5762/analyses/AN
curl -s -X POST "${H[@]}" http://localhost:3600/conversations/delete -d '{"ids":["K","K2"]}'
```

(K, K2 and AN are replaced by the ids noted.)
