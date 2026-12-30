# Validation 03 · The Guide in the studio

Feature: `playbook-studio` · Epic: `04-guide-and-source` · Ticket: `03-guide-view`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200`.

Shell preamble (typed once per shell):

```sh
T=http://localhost:5762; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

How to read and wait in the browser:

- Send a message by typing it in the composer named `Message to the Assistant` and pressing Enter once. Never click the send button afterwards: while a turn runs it is Stop.
- "The turn has ended" means the composer's placeholder reads `Ask a follow-up` again. Wait for it by condition, up to 300 s; never a fixed sleep.
- The Guide is on the outer page (not inside a frame). Wait for a text up to 20 s before reading it.

## Preconditions

- Conversation K (a real one): open `http://localhost:5774`, send `Reply with the single word ready. VALPS43.`, wait for the turn to end, read K from the address `/conversations/K`.
- Draft D: `curl -s -X POST "${H[@]}" $T/playbook-drafts -d '{"conversationId":"K"}'` → 201, note `id` as D. The Guide is written in the steps through the service, so every text on screen is known.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5774/conversations/K?playbook=D&piece=guide` | `Guide for the Assistant` is the selected piece of the strip; the panel reads `Ask for the Guide once the pieces are there.`; none of the texts `When to use it`, `Definitions`, `Read by the Assistant every time this playbook is used.` is on screen |
| 2 | `curl -s -X PUT "${H[@]}" -H 'X-Turn-Id: valps43-t1' $T/playbook-drafts/D/guide -d '{"sections":[{"key":"when-to-use","entries":[{"id":"which-tests","text":"VALPS43 Which tests are most often still pending at discharge?"}]},{"key":"definitions","entries":[{"id":"pending-test","term":"VALPS43 Pending test","text":"Ordered during the stay, with no final result at discharge."},{"id":"cancelled-orders","term":"VALPS43 Cancelled orders","text":"I left them out.","question":"VALPS43 should they count as pending?"},{"id":"panels","term":"VALPS43 Panels","text":"I counted every component.","question":"VALPS43 is a panel one test or several?"}]},{"key":"how-to-read","entries":[{"id":"what-is-high","term":"VALPS43 What counts as high","text":"I do not say whether a share is high or low.","question":"VALPS43 from what share should I point it out?"}]}]}'`; note from the answer's `questions` the id on `cancelled-orders` as Q1 and on `panels` as Q2. Reload the page | 200. The panel shows the line `Read by the Assistant every time this playbook is used. People who use the playbook do not see it.` and, in this order from top to bottom, the headings `When to use it`, `Definitions`, `How to read the result`, `What it does not cover`, `Examples` |
| 3 | Read the status beside each heading | `When to use it`: `Written from the pieces`. `Definitions`: `2 questions for you`. `How to read the result`: `1 question for you`. `What it does not cover` and `Examples`: `Not written yet` |
| 4 | Read the section `Definitions` | `VALPS43 Pending test` with `Ordered during the stay, with no final result at discharge.`; `VALPS43 Cancelled orders` with `I left them out.` and, under it, `Question for you: VALPS43 should they count as pending?`; `VALPS43 Panels` with `I counted every component.` and `Question for you: VALPS43 is a panel one test or several?`. The text `Changed` is nowhere in the panel |
| 5 | Read the foot of the Guide | The sentence `How the pieces work (which calculations run and which views they read) is not written here. The Assistant keeps that in its own working notes as it builds.` and a link `See them in Source` |
| 6 | Click on the text `I left them out.` and type `zzz`; then count the fields and buttons inside the Guide's body (below the strip): evaluate the number of `input`, `textarea`, `[contenteditable="true"]` and `button` elements between the note line and the foot line | `zzz` is not on the page; the count is 0 |
| 7 | `curl -s -X POST "${H[@]}" -H 'X-Turn-Id: valps43-t2' $T/playbook-drafts/D/guide/questions/Q1/answer -d '{"outcome":"answered","term":"VALPS43 Left out","text":"Cancelled orders, and tests ordered after discharge."}'` and `curl -s -X POST "${H[@]}" -H 'X-Turn-Id: valps43-t2' $T/playbook-drafts/D/guide/questions/Q2/answer -d '{"outcome":"dropped"}'`. Do not reload. Send `Reply with the single word ready.` in the composer and wait for the turn to end | Without a reload the section `Definitions` now reads `Answered by you`; it shows `VALPS43 Left out` with `Cancelled orders, and tests ordered after discharge.` and the mark `Changed` beside it; `VALPS43 Cancelled orders` is gone; neither `Question for you: VALPS43 should they count as pending?` nor `Question for you: VALPS43 is a panel one test or several?` is on screen; `VALPS43 Panels` shows with no `Changed` |
| 8 | Read `How to read the result` | Still `1 question for you`, with `Question for you: VALPS43 from what share should I point it out?` |
| 9 | Count the texts `Changed` in the panel | Exactly 1 |
| 10 | `curl -s -X PUT "${H[@]}" -H 'X-Turn-Id: valps43-t3' $T/playbook-drafts/D/guide -d '{"sections":[{"key":"examples","entries":[{"id":"oncology","text":"VALPS43 What are we still waiting on when patients leave Oncology?"}]}]}'`, then reload | `Examples` reads `Written from the pieces` and shows the entry with `Changed`; the entry `VALPS43 Left out` no longer carries `Changed` (exactly 1 `Changed` in the panel) |
| 11 | Press `See them in Source` | The address holds `playbook=D`, `view=source` and `file=working-notes.md`; the Source view shows with the file tab `Working notes` selected; the Guide's sections are not drawn |
| 12 | Press the tab `Page` of the studio header, then `Guide for the Assistant` in the strip | The Guide shows again with the note line and the five headings |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE "${H[@]}" $T/playbook-drafts/D
```

Then, in `http://localhost:5774/conversations`, select the conversation K (the one whose first message holds `VALPS43`) and delete it.
