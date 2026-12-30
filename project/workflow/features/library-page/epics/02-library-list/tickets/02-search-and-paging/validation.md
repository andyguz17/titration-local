# Validation 02 · Search and paging

Feature: `library-page` · Epic: `02-library-list` · Ticket: `02-search-and-paging`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 7 is up (the orchestrator starts it with stack.py). Web http://localhost:5874, titration http://localhost:5862, assistant http://localhost:3700.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5862/library` prints `200`.

## Preconditions

Every request carries `-H 'X-Organization-Id: northgate-health'`; requests with a body also `-H 'Content-Type: application/json'`.

- Two saved analyses, each made with: `POST http://localhost:5862/analyses/pages` → 201 (note `id`), `PUT http://localhost:5862/analyses/<id>/page` with `{"source":"export default function Page() { return null; }","change":"First draft"}` → 200, `PUT http://localhost:5862/analyses/<id>/library` → 201.
  - P1: `{"title":"VALL2 Alpha","conversationId":"vall2-1","origin":{"kind":"assistant"}}`
  - P2 (made after P1): `{"title":"VALL2 Beta","conversationId":"vall2-2","origin":{"kind":"assistant"}}`

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `GET http://localhost:5862/library?q=vall2` | 200; exactly two items, P2 first then P1; `counts.all` 2, `counts.analyses` 2; `nextCursor` null |
| 2 | `GET http://localhost:5862/library?q=VALL2%20alp` | 200; exactly one item, P1; `counts.all` 1 |
| 3 | `GET http://localhost:5862/library?q=vall2-no-such-thing` | 200; `items` empty; `counts.all` 0; `nextCursor` null |
| 4 | `GET http://localhost:5862/library?q=okafor` | 200; the items include only rows whose `owner` is "Maya Okafor"; `counts.all` 2 or more |
| 5 | `GET http://localhost:5862/library?q=vall2&limit=1` | 200; one item, P2; `counts.all` 2; `nextCursor` is a non-empty string, note it as C |
| 6 | `GET http://localhost:5862/library?q=vall2&limit=1&cursor=C` (C url-encoded) | 200; one item, P1; `nextCursor` null |
| 7 | `GET http://localhost:5862/library?limit=0`, then `?limit=101`, then `?cursor=garbage` | 400 each, each body with a `code` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5862/analyses/P1
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5862/analyses/P2
```
