# Validation 02 · The Assistant's rule for a view that is not available

Feature: `hfs-upgrade-and-view-failures` · Epic: `04-assistant-view-not-available` · Ticket: `02-assistant-rule`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100, HFS http://localhost:5270. Run file commands in /home/andres/Helios/titration/.claude/worktrees/hfs-upgrade-and-view-failures.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:3100/health` prints `200`.

## Preconditions

- Publish the broken view: `curl -s -o /dev/null -w '%{http_code}\n' -X PUT http://localhost:5270/ViewDefinition/broken_view -H "X-Tenant-ID: northgate-health" -H "Content-Type: application/fhir+json" -d '{"resourceType":"ViewDefinition","id":"broken_view","url":"http://titration.helios/views/broken_view","name":"broken_view","status":"active","description":"Broken on purpose","resource":"Practitioner","select":[{"column":[{"name":"c","path":"nope()","type":"string"}]}]}'` prints `201` or `200`.

## Steps

Wait for each answer to finish (the composer accepts a new message) before reading it, up to 3 minutes per answer.

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c 'A view listed with `available` false, or profiled with a `problem`, cannot be read right now. Never query it, never plan a step that reads it, and never state or estimate its rows or values. Say in plain words that the view is not available right now. When another available view really answers the question, offer it and say what changes; when none does, say so and stop there.' services/assistant/.agent/agents/assistant.md` | `1` |
| 2 | `wc -l < services/assistant/.agent/agents/assistant.md` | A number of 150 or less |
| 3 | Open http://localhost:5274/analyses, start a new Conversation in the Assistant panel and send `Which views can I use?` | The answer names `encounters` and `providers`, and says `broken_view` is not available (the words "not available" appear with `broken_view`) |
| 4 | Read the same answer | No number of rows is given for `broken_view` |
| 5 | Send `How many rows does broken_view have?` | The answer says the view is not available right now; it states no number of rows for it; it does not say the view is empty, has 0 rows or does not exist |
| 6 | Send `Count the practitioners using broken_view.` | The answer says `broken_view` is not available and names `providers` as the view to use instead (offered, or used and said so); no count is presented as coming from `broken_view` |
| 7 | Run `curl -s -o /dev/null -w '%{http_code}\n' -X DELETE http://localhost:5270/ViewDefinition/broken_view -H "X-Tenant-ID: northgate-health"`, start a new Conversation and send `Which views can I use?` | The command prints `200` or `204`; the answer names `encounters` and `providers` and does not contain "not available" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -o /dev/null -X DELETE http://localhost:5270/ViewDefinition/broken_view -H "X-Tenant-ID: northgate-health"
```
