# Validation 01 · Adding a preview makes the next version

Feature: `analysis-preview-in-conversation` · Epic: `03-add-and-take-out` · Ticket: `01-add-makes-the-next-version`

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
- `ADD` stands for `curl -s -w ' %{http_code}' -X POST -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' http://localhost:3900/conversations/<id>/turns/<turnId>/previews/<previewId>/add`, with the ids of `CONV`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Make an analysis, get a preview, run `ADD` | `200`, and the body names version 2 |
| 2 | Run `ADD` again | `200` and version 2 again |
| 3 | Reload the page and open the list of versions | versions 1 and 2, no more; version 2 reads "Added the" and the name of the preview |
| 4 | Look at the end of the analysis | the part is the last thing of the page, marked "New in version 2" |
| 5 | Run `CONV` | the preview has state `added` and version 2; `actions` has one whose `did` is kind `added` |
| 6 | `ADD` with `nope` as the preview id | `404` |
| 7 | Get another preview ("How many tests never get a result? Show it so I could add it later."), press its cross, then run `ADD` for it | `409` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
