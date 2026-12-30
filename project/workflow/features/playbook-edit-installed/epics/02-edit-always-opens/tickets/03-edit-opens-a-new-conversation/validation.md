# Validation 03 · The pencil opens a new conversation when the original was deleted

Feature: `playbook-edit-installed` · Epic: `02-edit-always-opens` · Ticket: `03-edit-opens-a-new-conversation`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3800/health` prints `200`.

## Preconditions

- `PB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py`. Type it in full. It makes and reads test data; run it without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- `call` prints the status, then the value picked. <N> is the name of the playbook, printed by `new` after "playbook".
- `PB again new`; `PB again add "Second analysis"`; `PB again publish`; `PB again write 1 two`.
- `PB kept new`; `PB kept publish`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | On http://localhost:5974/playbooks pick the playbook of `kept` and press "Edit this playbook" | The address holds the conversation id `PB kept new` printed |
| 2 | `PB again forget`; on http://localhost:5974/playbooks (reloaded) pick the playbook of `again` and press "Edit this playbook" | `conversation 404`; the studio opens with <N> in its header and two tabs; the address holds a conversation id that is not the one `PB again new` printed, kept as NEW; nowhere "This conversation does not exist." |
| 3 | Read the conversation beside the studio and the version line | No message yet, and the composer is there; the line reads "Version 1.1.0 · draft" |
| 4 | Reload the page | The same playbook, with two tabs |
| 5 | Go to Playbooks, pick it, press "Edit this playbook" | The address holds NEW |
| 6 | `PB again call GET /playbooks/{P} --pick "d['conversationId']"` | `200`; NEW |
| 7 | Open http://localhost:5974/conversations/ followed by the conversation id `PB again new` printed | "This conversation does not exist." |
| 8 | With the page Playbooks open on the playbook of `kept`, run `PB kept forget`; make every request to http://localhost:3800 fail in the browser (`browser_evaluate`: wrap `window.fetch` so a URL holding `/conversations` rejects); press "Edit this playbook" | The person stays on the playbook; "Not opened" and "The studio could not be opened. Try again." show under its head |
| 9 | Reload, pick it, press "Edit this playbook" | The studio opens on it, with one tab |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step. Run it for `kept` too. Delete on the page Conversations the ones steps 2 and 9 made.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py again clean
```
