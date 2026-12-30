# Validation 05 · The line under the composer

Feature: `playbook-studio-tabs` · Epic: `02-tabs` · Ticket: `05-composer-words`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:6074` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3900/health` prints `200`.

## Preconditions

- `PB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py`. Type it in full. It makes and reads test data; run it without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- `PB words new`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open the studio's address and read under the message box | "You are changing a playbook. People get your changes when you publish. Nothing here is saved to your Library." |
| 2 | Read the placeholder of the message box | "Say what the playbook should show or let people choose" |
| 3 | `PB words publish`; `PB words write 1 two`; reload | `published 1.0.0`; `written two`; under the message box: "You are changing a published playbook. People keep version 1.0.0 until you choose Publish changes." |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py words clean
```
