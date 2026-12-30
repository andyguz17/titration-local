# Validation 03 · The Assistant lists the Library

Feature: `library-page` · Epic: `02-library-list` · Ticket: `03-assistant-list-tool`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 7 is up (the orchestrator starts it with stack.py). Web http://localhost:5874, titration http://localhost:5862, assistant http://localhost:3700.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5874` prints `200`.

## Preconditions

Every titration request carries `-H 'X-Organization-Id: northgate-health'`; requests with a body also `-H 'Content-Type: application/json'`.

- Saved analysis T: `POST http://localhost:5862/analyses/pages` with `{"title":"VALL3 Zebra crossing counts","conversationId":"vall3-1","origin":{"kind":"assistant"}}` → 201, note `id` as T; `PUT http://localhost:5862/analyses/T/page` with `{"source":"export default function Page() { return null; }","change":"First draft"}` → 200; `PUT http://localhost:5862/analyses/T/library` → 201.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5874`, type in the composer `Which analyses in the Library have VALL3 in their name?` and send | Within 120 s an answer arrives whose text contains "VALL3 Zebra crossing counts" |
| 2 | Open the steps of that answer ("Worked for N s") | A step names the Library list tool (the text contains "library", any letter case) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5862/analyses/T
```

Then, in `http://localhost:5874/conversations`, select the conversation made in step 1 and delete it.
