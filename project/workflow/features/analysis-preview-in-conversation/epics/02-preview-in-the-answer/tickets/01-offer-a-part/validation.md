# Validation 01 · The Assistant offers a part with its answer

Feature: `analysis-preview-in-conversation` · Epic: `02-preview-in-the-answer` · Ticket: `01-offer-a-part`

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
| 1 | Make an analysis, get a preview, run `CONV` | a turn has `previews` with one entry or more; the first has a kind among table, number and chart, a name that is not empty and state `waiting` |
| 2 | In the output of `CONV` look at the entries of `previews` | no key named `sql` |
| 3 | Open the list of versions of the analysis (the button "Version 1") | it lists version 1 only |
| 4 | Start another new conversation, with no analysis, and send "In one sentence, what can you do?"; run `CONV` for it | no turn has an entry in `previews` |
| 5 | In the worktree: `pnpm --filter @titration/assistant test` | exit 0, no failed test |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
