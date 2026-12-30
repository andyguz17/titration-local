# Validation 01 · List the Library

Feature: `library-page` · Epic: `02-library-list` · Ticket: `01-list-library`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 7 is up (the orchestrator starts it with stack.py). Web http://localhost:5874, titration http://localhost:5862, assistant http://localhost:3700.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5862/library` prints `200`.

## Preconditions

Every request carries `-H 'X-Organization-Id: northgate-health'`; requests with a body also `-H 'Content-Type: application/json'`.

- Saved analysis A: `POST http://localhost:5862/analyses/pages` with `{"title":"VALL1 saved","conversationId":"vall1-a","origin":{"kind":"assistant"}}` → 201, note `id` as A. Then `PUT http://localhost:5862/analyses/A/page` with `{"source":"export default function Page() { return null; }","change":"First draft"}` → 200. Then `PUT http://localhost:5862/analyses/A/library` (no body) → 201.
- Draft D: the same create with title "VALL1 draft" and conversationId "vall1-d", and the same page write; no Library save. Note `id` as D.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `GET http://localhost:5862/library` | 200; JSON with `items` (array), `counts.all`, `counts.analyses`, `nextCursor` |
| 2 | In that answer, find the item whose `id` is A | It exists; `kind` is "analysis"; `title` is "VALL1 saved"; `origin.kind` is "assistant"; `version` is a number equal to `version` of `GET http://localhost:5862/analyses/A`; `dataAsOf` is null; `owner` is "Maya Okafor"; `updatedAt` is a timestamp of today |
| 3 | In the same answer, look for an item whose `id` is D | None |
| 4 | Compare `counts.all` and `counts.analyses` | Equal, 1 or more |
| 5 | `GET http://localhost:5862/library?kind=analysis` | 200; contains the item A |
| 6 | `GET http://localhost:5862/library?kind=report` | 400; the body has a `code` |
| 7 | `GET http://localhost:5862/library` without the `X-Organization-Id` header | Not 200 |
| 8 | `GET http://localhost:5862/library` with `-H 'X-Organization-Id: another-org'` | Not 200, or 200 with no item whose id is A |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5862/analyses/A
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5862/analyses/D
```
