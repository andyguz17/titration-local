# Validation 02 · The preview box in the answer

Feature: `analysis-preview-in-conversation` · Epic: `02-preview-in-the-answer` · Ticket: `02-the-preview-box`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:6074` prints `200`. The browser is 1440 px wide.

## Preconditions

- **Make an analysis**: open the web, start a new conversation, send "How are we doing on tests pending at discharge?" and wait until the turn ends and the page is drawn on the right (up to 10 minutes). If the Assistant asks something, take its first suggestion. Use your own new conversation; other validators work at the same time.
- **Get a preview**: in that conversation send "Which tests are pending most often? Just tell me here." and wait for the end of the turn. If the answer has no box with "not in the analysis yet", send once "Show me that as a table I could add later." No box after the second message is a fail.
- The id of the conversation is the last part of the address of the page; `CONV` stands for `curl -s -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' http://localhost:3900/conversations/<id>`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Make an analysis and get a preview | a box inside the answer: a name in bold and, at the right of the same line, "Table · not in the analysis yet" (or Number, or Chart) |
| 2 | Look at the body | a table, a number or a chart with real values; no scroll bar; at most 168 px high |
| 3 | Look at the foot, from left to right | an eye, a cross and "Add to analysis" |
| 4 | Point at the eye, then press it | the tooltip "See it full size"; pressing does nothing, the button is disabled |
| 5 | Point at the cross | the tooltip "Discard" |
| 6 | Read the line under the composer | "An answer shows what can go in the analysis. It goes in when you add it." with one box; "Each preview is added or discarded on its own." with two or more |
| 7 | Look at the analysis on the right | the version button still reads "Version 1" |
| 8 | Reload the page | the box is in the same answer with its three controls |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
