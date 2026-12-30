# Validation 03 · The lines of analyses and reports move to the list

Feature: `analysis-preview-in-conversation` · Epic: `01-what-you-did-and-what-changed` · Ticket: `03-analysis-and-report-lines`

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
| 1 | Make an analysis and look at the end of its turn | a list with a check and the text "Analysis made · Version 1"; it is the last thing of the turn, under the suggestions if there are any |
| 2 | Read the whole turn | there is exactly one list named "What changed"; no other line says "Version" |
| 3 | Send "Change the title of the page to Pending tests review" and wait for the end | the turn ends with one list whose last words are "Version 2" |
| 4 | Send "In one sentence, what does pending mean here?" and wait for the end | the answer has no list |
| 5 | Reload the page | the two lists are there with the same words, and the last answer has none |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
