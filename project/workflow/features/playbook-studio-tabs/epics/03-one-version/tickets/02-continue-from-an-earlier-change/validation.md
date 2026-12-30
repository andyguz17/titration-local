# Validation 02 · Continue from an earlier change

Feature: `playbook-studio-tabs` · Epic: `03-one-version` · Ticket: `02-continue-from-an-earlier-change`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:6074` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3900/health` prints `200`.

## Preconditions

- `PB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py`. Type it in full. It makes and reads test data; run it without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- `PB back new`, `PB back write 1 two`, `PB back add "Second analysis"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PB back call GET /playbook-drafts/{D}/changes --pick "[(i['id'], i['sentence']) for i in d['items']]"`; keep the id of "Page two" as C | `200`; three entries: "Added Second analysis", "Page two", "Started from …" |
| 2 | `PB back write 1 three`; `PB back call POST /playbook-drafts/{D}/changes/C/start --pick "len(d['pieces'])"` | `written three`; `200`; `1` |
| 3 | `PB back call GET /playbook-drafts/{D}/changes --pick "len(d['items']), d['items'][0]['sentence']"` | `200`; `(5, 'Went back to: Page two')` |
| 4 | Open the studio's address | One tab; the panel shows `two` |
| 5 | `PB back call POST /playbook-drafts/{D}/changes/00000000-0000-0000-0000-000000000000/start --pick "d['code']"` | `404`; `change_not_found` |
| 6 | In the studio open the version control, pick the change that starts "Started from", wait until the panel shows `one`, type `Add a second paragraph that says hello to this page.` and press Enter; wait until the Assistant's turn ends. It may be repeated once | The version line is the draft again; the panel shows `one` and the new paragraph, and not `two` |
| 7 | Reload and read the whole Conversation beside the studio (everything outside the region "Playbook"), scrolled from top to bottom | No line that reads "Version" followed by a whole number ("Version 2", "Version 3, made from version 1"); what the person asked and the Assistant's answer are there |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py back clean
```
