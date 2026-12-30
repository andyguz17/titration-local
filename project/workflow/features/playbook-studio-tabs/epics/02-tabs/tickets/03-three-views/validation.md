# Validation 03 · Analyses, Details, Source

Feature: `playbook-studio-tabs` · Epic: `02-tabs` · Ticket: `03-three-views`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:6074` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3900/health` prints `200`.

## Preconditions

- `PB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py`. Type it in full. It makes and reads test data; run it without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- `PB views new`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open the studio's address; read the views in the header of the region "Playbook" | Exactly "Analyses", "Details", "Source", with Analyses chosen; no "Try it", "Page" or "About" |
| 2 | Press "Details" | The name, "Checks the playbook studio." and one question show |
| 3 | Change what it is for to `Checks the views.` and leave the field; reload | Details is still the open view and shows "Checks the views." |
| 4 | Press "Source" | A list of files with `playbook.json` among them |
| 5 | `PB views call GET /playbook-drafts/{D} --pick "d['purpose']"` | `200`; `Checks the views.` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py views clean
```
