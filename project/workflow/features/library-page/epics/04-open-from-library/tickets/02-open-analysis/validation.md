# Validation 02 · Open an analysis from the Library

Feature: `library-page` · Epic: `04-open-from-library` · Ticket: `02-open-analysis`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 7 is up (the orchestrator starts it with stack.py). Web http://localhost:5874, titration http://localhost:5862, assistant http://localhost:3700.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5874` prints `200`.

## Preconditions

Every titration request carries `-H 'X-Organization-Id: northgate-health'`; assistant requests also `-H 'X-User-Id: maya'`; requests with a body also `-H 'Content-Type: application/json'`.

- A real turn: open `http://localhost:5874`, send `Reply with the single word ready.`, wait for the answer (up to 120 s), read the conversation id K from the address; from `GET http://localhost:3700/conversations/K` note the first turn's `id` as U and its `suggestions` as L (it may be empty).
- Saved analysis O, made in that turn: `POST http://localhost:5862/analyses/pages` with `{"title":"VALO2 Open me","conversationId":"valo2-1","origin":{"kind":"assistant"}}` → 201, note `id` as O; `PUT http://localhost:5862/analyses/O/page` with `-H 'X-Turn-Id: U'` and `{"source":"export default function Page() { return <p>VALO2 body</p>; }","change":"First draft"}` → 200; `PUT http://localhost:5862/analyses/O/library` → 201.
- Saved analysis N, made in no turn: the same three requests with title "VALO2 No turn", conversationId "valo2-2" and no `X-Turn-Id`; note `id` as N.
- Note the number of items of `GET http://localhost:3700/conversations` (first page) as C.

- Reading the panel: the body of the analysis (texts such as the page's paragraph) is drawn inside the panel's frame (`iframe` with `artifact-frame.html`), which the outer page cannot read. Read it through the frame (`page.frameLocator('iframe')` or `page.frames()`), waiting up to 15 s. The outer page always carries a hidden "Nothing here yet." text in the panel: ignore it.
- Sending a message: fill the composer and press Enter once. Never click the send button afterwards: while the turn runs it is the Stop button and a click ends the turn as "Stopped".

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5874/library` and pick the name "VALO2 Open me" | The address ends `/library/O` |
| 2 | Read the right side | The analysis panel shows the title "VALO2 Open me", the text "VALO2 body" and "in the Library" |
| 3 | Read the left side | The heading "Ask about this analysis"; the line "Or say what to change. The page on the right updates as it is made."; a composer; under the invitation exactly the texts of L, in order (nothing when L is empty) |
| 4 | Look at the menu | It is a rail (icons only, no "Recent" list) |
| 5 | Reload the page | Steps 2 and 3 still hold; the address still ends `/library/O` |
| 6 | `GET http://localhost:3700/conversations` | The same number of items as C |
| 7 | Open `http://localhost:5874/library/N` | The panel shows "VALO2 No turn"; the left shows the heading "Ask about this analysis" and no suggestions; no error text |
| 8 | Open `http://localhost:5874/conversations/K?analysis=O` | The conversation K with the panel showing "VALO2 Open me" |
| 9 | Open `http://localhost:5874/library/valo2-no-such-id` | The panel says the analysis is not found (no "VALO2" title); the heading "Ask about this analysis" is still on the left |
| 10 | Pick "Library" in the rail | The address ends `/library` and the menu is whole again |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5862/analyses/O
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5862/analyses/N
```

Then, in `http://localhost:5874/conversations`, select the conversation K and delete it.
