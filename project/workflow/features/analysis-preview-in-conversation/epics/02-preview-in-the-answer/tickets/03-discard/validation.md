# Validation 03 · Discard a preview

Feature: `analysis-preview-in-conversation` · Epic: `02-preview-in-the-answer` · Ticket: `03-discard`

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
| 1 | Make an analysis, get a preview and press its cross | the box goes; in its place "Preview discarded"; the sentence of the answer is still there |
| 2 | Look at the version button on the right | "Version 1" |
| 3 | Reload the page | "Preview discarded" in the same place; no box |
| 4 | Run `CONV` | that preview has state `discarded` |
| 5 | With the ids of `CONV`: `curl -s -o /dev/null -w '%{http_code}' -X POST -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' http://localhost:3900/conversations/<id>/turns/<turnId>/previews/<previewId>/discard` | `200` |
| 6 | The same with `nope` as the preview id | `404` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
