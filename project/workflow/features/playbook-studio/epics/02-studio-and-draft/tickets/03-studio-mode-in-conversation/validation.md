# Validation 03 · The studio in the conversation

Feature: `playbook-studio` · Epic: `02-studio-and-draft` · Ticket: `03-studio-mode-in-conversation`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200`.

## Preconditions

Every titration request carries `-H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json'`; assistant requests carry `-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json'`. Shell variables, set in one shell session: `T=http://localhost:5762`, `A=http://localhost:3600`.

- Conversation K (a real one, the page needs it): open `http://localhost:5774`, send `Reply with the single word ready.`, wait for the answer (up to 120 s), read K from the address `/conversations/K`. Send with Enter once; never click the send button afterwards (while a turn runs it is Stop).
- Analysis AN, made by the Assistant, in K, with a page:
  1. `curl -s -X POST $T/analyses/pages -d '{"title":"VALPS23 Pending tests","conversationId":"K","origin":{"kind":"assistant"}}'` → 201, note `id` as AN.
  2. `curl -s -X PUT $T/analyses/AN/page -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALPS23 Pending tests\"><Stat label=\"VALPS23 Total\" value=\"42\" /></AnalysisPage>;\n}\n","change":"First draft"}'` → 200.
- Conversation K2, with no turn: `curl -s -X POST $A/conversations -d '{"origin":{"path":"/playbooks","label":"Playbooks"}}'` → 201, note `id` as K2. Its draft from nothing: `curl -s -X POST $T/playbook-drafts -d '{"conversationId":"K2"}'` → 201, note `id` as D2.
- Before step 1, `curl -s -o /dev/null -w '%{http_code}' $T/conversations/K/playbook-draft` prints `404`.
- Browser steps read the page's visible texts, roles and accessible names. The page of an analysis is drawn inside a frame: read it through the frame (`page.frameLocator('iframe')` or `page.frames()`), waiting up to 15 s.
- A failing request is provoked with Playwright request interception (`browser_run_code_unsafe`: `page.route('**/playbook-drafts', route => route.request().method() === 'POST' ? route.fulfill({status: 500, contentType: 'application/json', body: '{}'}) : route.continue())`), removed with `page.unroute('**/playbook-drafts')` before the next step. For a read, the pattern is `**/playbook-drafts/D` with the draft's id.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5774/conversations/K?analysis=AN` | The panel named `Analysis` shows `VALPS23 Pending tests`; its header has the buttons `Save as playbook` and `Save to Library`; under the composer there is no text `You are making a playbook` |
| 2 | With `POST **/playbook-drafts` answered 500 (intercepted), press `Save as playbook` | The text `The playbook could not be started. Nothing was changed; try again.` shows; the panel `Analysis` is still there with `Save as playbook`; the address still has `analysis=AN` |
| 3 | Remove the interception and press `Save as playbook` | Within 10 s: the address is `/conversations/K?playbook=<an id>` (note it as D) with no `analysis`; the panel named `Playbook` is on the right, its title is `VALPS23 Pending tests` and its subtitle `Playbook · draft, not published`; no panel named `Analysis` |
| 4 | `curl -s $T/conversations/K/playbook-draft` | 200; `id` is D; `status` "draft"; `startedFrom.analysisId` is AN; `pieces` holds an entry `{"kind":"analysis","id":"AN",…}` |
| 5 | Read the header of the panel | A group with `Page` (pressed), `Try it`, `About`, `Source`; `Try it` is disabled and its hint reads `Comes with Try it`; a button `Publish`; a button `Close`; the menu is a rail (icons only) |
| 6 | Read the body of the panel through the frame | The text `VALPS23 Total` and `42` show (the page of the analysis) |
| 7 | Read the conversation and the composer | Under the composer the line `You are making a playbook. Nothing is published until you choose Publish.`; the composer's placeholder is `Say what the playbook should show or let people choose`; the thread shows the line `Making a playbook from VALPS23 Pending tests` and, under it, a row with `VALPS23 Pending tests` and `Playbook · open on the right` |
| 8 | Press `Close` | The panel goes; the address is `/conversations/K` with no `playbook`; the line under the composer is still there; the row of step 7 now reads `Playbook` without `open on the right`; the menu is whole again |
| 9 | Press the row of the draft | The address is `/conversations/K?playbook=D`; the panel `Playbook` is back |
| 10 | Open `http://localhost:5774/conversations` (the list), then open `http://localhost:5774/conversations/K` | The address becomes `/conversations/K?playbook=D`; the panel `Playbook` shows `VALPS23 Pending tests` and the line under the composer is there |
| 11 | Open `http://localhost:5774/conversations/K?analysis=AN` | The panel `Analysis` shows `VALPS23 Pending tests`; its header has `Save to Library` and no `Save as playbook`; the address has no `playbook`; the line under the composer is still there. Then press the draft's row: the panel `Playbook` is back |
| 12 | With `http://localhost:5774/conversations/K?playbook=D` open, send (Enter once) `Reply with the single word ready.`, wait until the composer's send button is no longer Stop (up to 120 s), and read the request body of the `POST` to `/conversations/K/turns` in the network requests | Its `context` holds the item `{"kind":"playbook","id":"D","label":"VALPS23 Pending tests"}` (a `version` key may be absent); the studio is still open after the turn |
| 13 | Open `http://localhost:5774/conversations/K2?playbook=D2` | The panel `Playbook` has the title `New playbook` and the subtitle `Playbook · draft, not published`; its body shows `No pieces yet` and `Ask for an analysis in the conversation. It shows here as the first piece.`; the thread shows `Making a new playbook`; the line `You are making a playbook. Nothing is published until you choose Publish.` is under the composer |
| 14 | Open `http://localhost:5774/conversations/K?playbook=valps23-no-such-draft` | A header with `Close` only and the text `This playbook does not exist.` |
| 15 | Open `http://localhost:5774/conversations/K?playbook=D` with every request `GET **/playbook-drafts/D` answered 500 (intercepted) | The text `This playbook could not be loaded.` and `Nothing was lost. Try again in a moment.` and a button `Try again` |
| 16 | Remove the interception and press `Try again` | The panel shows the title `VALPS23 Pending tests` and `Playbook · draft, not published` |
| 17 | `curl -s -o /dev/null -w '%{http_code}' -X DELETE $T/playbook-drafts/D` (prints `204`). In the page of step 16 send (Enter once) `Reply with the single word ready.` and wait until the send button is no longer Stop (up to 120 s) | After the turn: no panel named `Playbook`; the address has no `playbook`; no line `You are making a playbook` under the composer; the thread no longer shows `Making a playbook from VALPS23 Pending tests` |
| 18 | Open `http://localhost:5774/conversations/K?analysis=AN` | The header has `Save as playbook` again |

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
