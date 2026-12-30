# Validation 02 · The page and its table

Feature: `library-page` · Epic: `03-library-page` · Ticket: `02-page-and-table`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 7 is up (the orchestrator starts it with stack.py). Web http://localhost:5874, titration http://localhost:5862, assistant http://localhost:3700.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5874` prints `200`.

## Preconditions

Every titration request carries `-H 'X-Organization-Id: northgate-health'`; requests with a body also `-H 'Content-Type: application/json'`.

- Saved analysis W: `POST http://localhost:5862/analyses/pages` with `{"title":"VALP2 Page row","conversationId":"valp2-1","origin":{"kind":"assistant"}}` → 201, note `id` as W; `PUT http://localhost:5862/analyses/W/page` with `{"source":"export default function Page() { return null; }","change":"First draft"}` → 200; `PUT http://localhost:5862/analyses/W/library` → 201. Note `version` of `GET http://localhost:5862/analyses/W` as V and `counts.all` of `GET http://localhost:5862/library` as N.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5874` and pick "Library" in the menu | The address ends `/library`; the Library entry is marked current; heading "Library"; the text "Everything you and your team have saved: analyses and reports."; a button "New conversation" |
| 2 | Read the filters | "All" and "Analyses" each with a number of N or more; "Reports" is disabled and has no number |
| 3 | Read the table's column headers | Exactly Name, Data, Owner, Updated; nothing reads "Status"; nothing on the page reads "Updated, newest first" |
| 4 | Find the row named "VALP2 Page row" | Its second line reads "Analysis · made by the Assistant, no playbook · version V"; Data is a dash; Owner "Maya Okafor"; Updated starts with "Today" |
| 5 | Read the link of the name "VALP2 Page row" | It leads to `/library/W` |
| 6 | Pick "Analyses" | The row "VALP2 Page row" is still listed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5862/analyses/W
```
