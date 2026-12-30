# Validation 02 · What is seen after Add

Feature: `analysis-preview-in-conversation` · Epic: `03-add-and-take-out` · Ticket: `02-after-add-in-the-conversation`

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
| 1 | Make an analysis, get a preview, note its name and double-click "Add to analysis" | the version button on the right ends at "Version 2", never at "Version 3" |
| 2 | Look at the page on the right | it is scrolled to the part, the last of the page, with "New in version 2"; the line under the header has "1 new in this version" |
| 3 | Look at the conversation | no box; on the right "You added the table to the analysis" (chart or number by its kind); under it a list with two lines: the kind, the name in bold and "added at the end · Take it out"; and "Version 2" |
| 4 | Read the line under the composer | "Every change you ask for becomes a new version." when no other preview waits |
| 5 | Reload the page | the same tag and the same two lines, once |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
