# Validation 02 · What the person did is kept with the conversation

Feature: `analysis-preview-in-conversation` · Epic: `01-what-you-did-and-what-changed` · Ticket: `02-kept-with-the-conversation`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:6074` prints `200`. The browser is 1440 px wide.

## Preconditions

- `H` stands for `-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor'`. Create a conversation: `curl -s -X POST H -H 'Content-Type: application/json' -d '{}' http://localhost:3900/conversations`; its `id` is C.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s H http://localhost:3900/conversations/C` | 200 body with `"actions":[]` |
| 2 | `curl -s -w '%{http_code}' -X POST H -H 'Content-Type: application/json' -d '{"did":{"kind":"chose","control":"Save to Library"},"changes":[]}' http://localhost:3900/conversations/C/actions` | `201`; the body has an `id`, a time and `"afterTurnId":null` |
| 3 | The same with `"control":"Publish"`, then GET the conversation | `201`; `actions` has two, "Save to Library" first and "Publish" second |
| 4 | The POST of step 2 with `"kind":"nonsense"` | `400` |
| 5 | The POST of step 2 with `"control":""` | `400` |
| 6 | The POST of step 2 with `X-Organization-Id: other-org` | `404` |
| 7 | GET the conversation again with the first headers | still exactly two actions |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
