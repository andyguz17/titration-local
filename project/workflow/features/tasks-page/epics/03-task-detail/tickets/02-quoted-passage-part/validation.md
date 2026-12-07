# Validation 02 · The quoted passage part in the library

Feature: `tasks-page` · Epic: `03-task-detail` · Ticket: `02-quoted-passage-part`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. It never starts, stops or kills a server, a container or a process.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200, catalog http://localhost:6206.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:6206` prints `200`.

## Preconditions

- Find the two story ids: `curl -s http://localhost:6206/index.json \| python3 -c "import json,sys;[print(k) for k,v in json.load(sys.stdin)['entries'].items() if v.get('type')=='story' and v['name'] in ('Passage report','Passage long quote')]"`. It prints two ids, called REPORT and LONG below; if it prints fewer than two, step 1 fails.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run the command of the preconditions | Two ids |
| 2 | Open `http://localhost:6206/iframe.html?id=REPORT&viewMode=story` | A `blockquote` with the text "Oncology (24.8%) and Hospital Medicine (21.3%) have the highest share of discharges with a pending test."; under it "Laboratory Stewardship: Q3 2026 Executive Briefing" and "Report · Findings · version 1.0.0"; a button "Open at this passage" |
| 3 | Press Tab until the button has the focus | The button "Open at this passage" is the focused element |
| 4 | Open `http://localhost:6206/iframe.html?id=LONG&viewMode=story` in a window 1024 px wide and compare the `scrollWidth` and `clientWidth` of the `blockquote` | They are equal, and the quote takes more than one line |
| 5 | Open `http://localhost:6206/iframe.html?id=REPORT&viewMode=story&globals=theme:dark` | The story renders with the same texts; `html` or an ancestor of the part carries `data-theme="dark"` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
