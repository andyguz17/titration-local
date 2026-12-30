# Validation 01 · The preview is pulled across

Feature: `analysis-preview-in-conversation` · Epic: `04-motion` · Ticket: `01-pull-across`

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
| 1 | Make an analysis, get a preview, scroll so the box is in view, press "Add to analysis" and take screenshots every 300 ms until it ends | at least one shows a copy of the part outside its box, between the conversation and the analysis, and at least one shows a dashed outline at the end of the page |
| 2 | Wait 4 seconds and look | no copy and no dashed outline; the part is at the end of the page with "New in version 2"; the tag and the list are in the conversation |
| 3 | Reload the page and look for 5 seconds | nothing travels |
| 4 | Emulate reduced motion (media `prefers-reduced-motion: reduce`), get another preview ("How many tests never get a result? Show it so I could add it later."), press "Add to analysis" and take screenshots every 300 ms | no copy and no dashed outline in any; the part is at the end of the page with "New in version 3" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
