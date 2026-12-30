# Validation 01 · The suggestions of the newest version

Feature: `library-page` · Epic: `04-open-from-library` · Ticket: `01-version-suggestions`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 7 is up (the orchestrator starts it with stack.py). Web http://localhost:5874, titration http://localhost:5862, assistant http://localhost:3700.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5862/library` prints `200`.

## Preconditions

Every request carries `-H 'X-Organization-Id: northgate-health'`; assistant requests also `-H 'X-User-Id: maya'`; requests with a body also `-H 'Content-Type: application/json'`.

- Analysis S: `POST http://localhost:5862/analyses/pages` with `{"title":"VALO1 Turn","conversationId":"valo1-1","origin":{"kind":"assistant"}}` → 201, note `id` as S.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PUT http://localhost:5862/analyses/S/page` with the extra header `-H 'X-Turn-Id: valo1-turn-a'` and body `{"source":"export default function Page() { return null; }","change":"First draft"}` | 200 |
| 2 | `GET http://localhost:5862/analyses/S` | 200; `madeInTurn` is "valo1-turn-a" |
| 3 | `PUT http://localhost:5862/analyses/S/page` with `-H 'X-Turn-Id: valo1-turn-b'` and body `{"source":"export default function Page() { return <p>two</p>; }","change":"Second draft"}`, then `GET http://localhost:5862/analyses/S` | 200 both; `madeInTurn` is "valo1-turn-b" |
| 4 | `GET http://localhost:3700/turns/valo1-no-such-turn/suggestions` | 404; the body has a `code` |
| 5 | `POST http://localhost:3700/conversations` with `{"origin":{"path":"/library","label":"Library"}}` → note `id` as K. `POST http://localhost:3700/conversations/K/turns` with the body the web sends for a question, question text `Reply with the single word ready.`; wait until `GET http://localhost:3700/conversations/K` shows its first turn `answered` (up to 120 s). Note that turn's `id` as U and its `suggestions` as L | The turn is `answered`; L is a list (it may be empty) |
| 6 | `GET http://localhost:3700/turns/U/suggestions` | 200; `suggestions` equals L, same texts, same order |

If step 5's request body is not known to the validator, do step 5 in the browser instead: open `http://localhost:5874`, send `Reply with the single word ready.`, read the conversation id from the address, and read U and L from `GET http://localhost:3700/conversations/<id>`.

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5862/analyses/S
```

Then, in `http://localhost:5874/conversations`, select the conversation made in step 5 and delete it.
