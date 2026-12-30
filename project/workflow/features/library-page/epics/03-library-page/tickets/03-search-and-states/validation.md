# Validation 03 · Search, more rows, and the four states

Feature: `library-page` · Epic: `03-library-page` · Ticket: `03-search-and-states`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 7 is up (the orchestrator starts it with stack.py). Web http://localhost:5874, titration http://localhost:5862, assistant http://localhost:3700.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5874` prints `200`.

## Preconditions

Every titration request carries `-H 'X-Organization-Id: northgate-health'`; requests with a body also `-H 'Content-Type: application/json'`.

- Two saved analyses, each made with `POST http://localhost:5862/analyses/pages` → 201 (note `id`), `PUT http://localhost:5862/analyses/<id>/page` with `{"source":"export default function Page() { return null; }","change":"First draft"}` → 200, `PUT http://localhost:5862/analyses/<id>/library` → 201:
  - Q1: `{"title":"VALP3 Quartz","conversationId":"valp3-1","origin":{"kind":"assistant"}}`
  - Q2: `{"title":"VALP3 Quince","conversationId":"valp3-2","origin":{"kind":"assistant"}}`

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5874/library` | A search field with the placeholder "Search by name, playbook or person" |
| 2 | Type `valp3` in the search and wait 2 s | Exactly two rows, "VALP3 Quince" and "VALP3 Quartz"; "All" shows 2 and "Analyses" shows 2 |
| 3 | Type `valp3 quar` in the search and wait 2 s | Exactly one row, "VALP3 Quartz"; "All" shows 1 |
| 4 | Type `valp3-zzzz` in the search and wait 2 s | No table rows; the texts "Nothing in the Library matches this search" and "Nothing saved has “valp3-zzzz” in its name, its playbook or its owner."; a button "Clear search"; the heading "Library" and the filters are still there; "All" shows 0 |
| 5 | Press "Clear search" | The search field is empty; the rows "VALP3 Quince" and "VALP3 Quartz" are listed again |
| 6 | In `/home/andres/Helios/titration/.claude/worktrees/library-page`: `pnpm --filter @titration/web test` | Exit 0, no failed test |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5862/analyses/Q1
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5862/analyses/Q2
```
