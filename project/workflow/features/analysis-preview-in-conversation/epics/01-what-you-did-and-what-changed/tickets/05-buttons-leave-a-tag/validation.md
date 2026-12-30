# Validation 05 · The buttons that change something leave a tag

Feature: `analysis-preview-in-conversation` · Epic: `01-what-you-did-and-what-changed` · Ticket: `05-buttons-leave-a-tag`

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
| 1 | Make an analysis and press Save to Library; confirm the name if it asks | on the right "You chose Save to Library"; under it a list with "Saved to the Library" |
| 2 | Count "Saved to the Library" in the conversation | once |
| 3 | Click the tag | nothing happens |
| 4 | Press Create report and wait for the turn to end (up to 10 minutes) | the turn opens with "You chose Create report" on the right and ends with one list that names the report |
| 5 | Reload and open the same conversation | both tags and their lists are in the same order, each once |
| 6 | Run `CONV` | `actions` holds one with control "Save to Library" and none with "Create report" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
