# Validation 03 · The first message starts a conversation about the analysis

Feature: `library-page` · Epic: `04-open-from-library` · Ticket: `03-first-message`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 7 is up (the orchestrator starts it with stack.py). Web http://localhost:5874, titration http://localhost:5862, assistant http://localhost:3700.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5874` prints `200`.

## Preconditions

Every titration request carries `-H 'X-Organization-Id: northgate-health'`; requests with a body also `-H 'Content-Type: application/json'`.

- Saved analysis M: `POST http://localhost:5862/analyses/pages` with `{"title":"VALO3 Marmalade tally","conversationId":"valo3-1","origin":{"kind":"assistant"}}` → 201, note `id` as M; `PUT http://localhost:5862/analyses/M/page` with `{"source":"export default function Page() { return <p>VALO3 body</p>; }","change":"First draft"}` → 200; `PUT http://localhost:5862/analyses/M/library` → 201.

- Reading the panel: the body of the analysis (texts such as the page's paragraph) is drawn inside the panel's frame (`iframe` with `artifact-frame.html`), which the outer page cannot read. Read it through the frame (`page.frameLocator('iframe')` or `page.frames()`), waiting up to 15 s. The outer page always carries a hidden "Nothing here yet." text in the panel: ignore it.
- Sending a message: fill the composer and press Enter once. Never click the send button afterwards: while the turn runs it is the Stop button and a click ends the turn as "Stopped".

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5874/library/M` | The panel shows "VALO3 Marmalade tally"; the left shows "Ask about this analysis" |
| 2 | Type `What is the title of this analysis?` in the composer and send | Within 10 s the address is `/conversations/<an id>?analysis=M` (note the id as K); the question shows as the first turn; the panel still shows "VALO3 Marmalade tally" and the text "VALO3 body" |
| 3 | Wait for the answer (up to 120 s) | An answer arrives whose text contains "Marmalade" |
| 4 | Open `http://localhost:5874/conversations` | A conversation made now is listed; opening it shows the question of step 2 |
| 5 | Open `http://localhost:5874/library` and pick "VALO3 Marmalade tally" | The address ends `/library/M`; the left shows "Ask about this analysis" and no turns |
| 6 | Note the version label of the panel (for example "Version 2") as V. In the composer of that page send `Change the page so its paragraph reads VALO3 changed body. No data is needed.` | Within 10 s the address is `/conversations/<an id>?analysis=M` |
| 7 | Wait up to 120 s without reloading or leaving the page | The panel's version label becomes the next number after V and the panel shows the text "VALO3 changed body"; `GET http://localhost:5862/analyses/M` has the same `version` number as the label |
| 8 | Read the answer of that turn | It does not say that a check could not run |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5862/analyses/M
```

Then, in `http://localhost:5874/conversations`, select the conversation K and delete it.
