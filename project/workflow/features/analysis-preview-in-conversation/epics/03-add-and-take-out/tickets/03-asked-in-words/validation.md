# Validation 03 · Asked in words, the part has its row

Feature: `analysis-preview-in-conversation` · Epic: `03-add-and-take-out` · Ticket: `03-asked-in-words`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:6074` prints `200`. The browser is 1440 px wide.

## Preconditions

- **Make an analysis**: open the web, start a new conversation, send "How are we doing on tests pending at discharge?" and wait until the turn ends and the page is drawn on the right (up to 10 minutes). If the Assistant asks something, take its first suggestion. Use your own new conversation; other validators work at the same time.
- The id of the conversation is the last part of the address of the page; `CONV` stands for `curl -s -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' http://localhost:3900/conversations/<id>`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Make an analysis and send "Add a table of the tests pending most often"; wait for the end | the answer has no box with "not in the analysis yet"; the version button reads "Version 2" |
| 2 | Look at the end of the turn | one list: a line that starts "Table", a name in bold, "added", and the link "Take it out"; and the line "Version 2"; no tag "You added" |
| 3 | Look at the page | the new table has "New in version 2" |
| 4 | Send "Change the title of the page to Pending tests review" and wait | the turn ends with one list that ends "Version 3" and has no "Take it out" |
| 5 | Reload | the lists read the same |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
