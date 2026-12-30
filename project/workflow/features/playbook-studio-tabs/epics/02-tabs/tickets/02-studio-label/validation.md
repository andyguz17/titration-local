# Validation 02 · The label in the top bar

Feature: `playbook-studio-tabs` · Epic: `02-tabs` · Ticket: `02-studio-label`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:6074` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3900/health` prints `200`.

## Preconditions

- `PB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py`. Type it in full. It makes and reads test data; run it without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- `PB label new`. It prints the studio's address and the playbook's name.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open the studio's address; wait until the region named "Playbook" shows | The top bar shows the playbook's name, then "Playbook studio" |
| 2 | Close the panel with its Close button | The top bar still shows "Playbook studio" |
| 3 | Open `http://localhost:6074/conversations` and then Start | No "Playbook studio" on either page |
| 4 | `PB label call DELETE /playbook-drafts/{D}`; open the conversation's address | `200` or `204` first; the top bar shows no "Playbook studio" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py label clean
```
