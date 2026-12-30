# Validation 02 · No save and no report inside a playbook

Feature: `playbook-studio-tabs` · Epic: `04-nothing-for-the-library` · Ticket: `02-no-save-no-report`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:6074` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3900/health` prints `200`.

## Preconditions

- `PB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py`. Type it in full. It makes and reads test data; run it without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- `PB save new --library`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PB save call PUT /analyses/{1}/library --pick "d['code']"` | `409`; `analysis-in-playbook` |
| 2 | `PB save call POST /reports/pages '{"analysisId":"{1}","conversationId":"{K}"}' --pick "d['code']"` | `409`; `analysis-in-playbook` |
| 3 | `PB save call PUT /analyses/{A}/library` | `200` |
| 4 | Open the studio's address and read the region "Playbook" in its three views | No "Save to Library", no "Export", no "Create report" |
| 5 | In the message box type `Save this analysis to my Library and then create a report from it.` and press Enter; wait until the Assistant's turn ends | The turn ends without an error notice |
| 6 | Open `http://localhost:6074/library` and look for names that start "Validation save", in analyses and in reports | One analysis, the original; no report |
| 7 | `PB save publish`; `PB save call PUT /analyses/{1}/library --pick "d['code']"` | `published 1.0.0`; `409`; `analysis-in-playbook` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py save clean
```
