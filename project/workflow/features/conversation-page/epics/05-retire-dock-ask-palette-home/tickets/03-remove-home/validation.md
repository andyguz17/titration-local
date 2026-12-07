# Validation 03 · Remove Home

Feature: `conversation-page` · Epic: `05-retire-dock-ask-palette-home` · Ticket: `03-remove-home`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: GET http://localhost:5474 answers 200 and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5462/organization/clock -H 'X-Organization-Id: northgate-health'` prints `200`.

## Preconditions

- The browser window is 1440 px wide.
- An open task exists, its id kept in a file:

```sh
curl -s -X POST http://localhost:5462/tasks -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" -d '{"line":"CP0503 home check","details":null,"dueOn":null,"origin":{"kind":"by-hand","page":null},"reference":null}' | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])" > /tmp/cp0503-task.id; cat /tmp/cp0503-task.id
```

- The command prints an id. `TID` below is the content of `/tmp/cp0503-task.id`; type it literally in the address.
- `HOME` is this expression, evaluated in the page; it answers the Home texts that are on screen:

```js
() => {
  const text = document.body.innerText.toLowerCase();
  return JSON.stringify(["needs you", "pick up where you left off", "coming up", "start here"].filter((entry) => text.includes(entry)));
}
```

- `PATHS` is this command; it reads the document the service serves:

```sh
curl -s http://localhost:5462/openapi/v1.json | python3 -c "import json,sys; p=json.load(sys.stdin)['paths']; print('/home/recent' in p, '/home/upcoming' in p, '/home/attention' in p, '/home/sources' in p)"
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474/ and wait up to 60 s for the text box with the placeholder "Ask about your lab, or say what you want to make" | The page shows a greeting that starts with "Good morning", "Good afternoon" or "Good evening", and the text "Ways to start" |
| 2 | Evaluate `HOME` | `[]` |
| 3 | `curl -s -o /dev/null -w '%{http_code}' http://localhost:5462/home/recent -H 'X-Organization-Id: northgate-health'` | `404` |
| 4 | `curl -s -o /dev/null -w '%{http_code}' http://localhost:5462/home/upcoming -H 'X-Organization-Id: northgate-health'` | `404` |
| 5 | `curl -s -w ' %{http_code}' http://localhost:5462/home/attention -H 'X-Organization-Id: northgate-health'` | Ends with ` 200`; the body contains `"items"` |
| 6 | `curl -s -o /tmp/cp0503-sources.json -w '%{http_code}' http://localhost:5462/home/sources -H 'X-Organization-Id: northgate-health'` | `200` or `503`. Keep the number for step 8 |
| 7 | Run `PATHS` | `False False True True` |
| 8 | Look at the composer of Start (the page of step 1; reload it and wait up to 60 s for the text box if it was left) | When step 6 printed `200`: the composer shows a note that begins "Data as of". When it printed `503`: no text "Data as of" is on the page |
| 9 | Open http://localhost:5474/tasks and wait up to 60 s for the button "New task". Click the heading "Tasks" so no field has the focus, press `g` then `h`, wait 2 s | The address is still http://localhost:5474/tasks; "CP0503 home check" is listed |
| 10 | Evaluate `HOME` | `[]` |
| 11 | Open http://localhost:5474/tasks?task=TID and wait up to 30 s for the detail | The detail shows the line "CP0503 home check" |
| 12 | Open http://localhost:5474/data/sources and wait up to 60 s for the heading "Sources"; evaluate `HOME` | The heading shows; `[]` |
| 13 | Open http://localhost:5474/cds-hooks and wait up to 60 s for the heading "CDS Hooks"; evaluate `HOME` | The heading shows; `[]` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). A task cannot be deleted; it is left done.

```sh
curl -s -o /dev/null -X PUT "http://localhost:5462/tasks/$(cat /tmp/cp0503-task.id)/status" -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -d '{"status":"done"}'; rm -f /tmp/cp0503-task.id /tmp/cp0503-sources.json
```
