# Validation 03 · The version line and its list

Feature: `playbook-studio-tabs` · Epic: `03-one-version` · Ticket: `03-version-line-and-list`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:6074` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3900/health` prints `200`.

## Preconditions

- `PB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py`. Type it in full. It makes and reads test data; run it without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- `PB line new`, then `PB line write 1 two`.
- "The line" is the group named "Version" under the header of the region "Playbook".

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open the studio's address and read the line | In this order: "Version 1.0.0 · draft", "Page two", a time of today, "Preview with Northgate Health data" |
| 2 | With the page open, run `PB line add "Second analysis"`; reload; press the other tab | The line reads "Added Second analysis" before and after changing tab |
| 3 | Press "Version 1.0.0 · draft" | A list: the draft with "Added Second analysis", "Page two" and an entry that starts "Started from", newest first, each with a time; no entry reads "Version 2" or "Version 3" |
| 4 | Pick "Page two" | One tab; the panel shows `two`; "Back to the draft" shows; no "Publish", no "Discard this playbook", no "Ask for another analysis" |
| 5 | Reload, then press "Details" | Still the earlier change; pressing the name opens no text box |
| 6 | Press "Back to the draft" | Two tabs; "Publish" is back |
| 7 | `PB line call DELETE /playbook-drafts/{D}/pieces/{2}`; `PB line publish`; reload | `200`; `published 1.0.0`; the control reads "Version 1.0.0" with no "draft"; the line says "People get this version" |
| 8 | `PB line write 1 three`; reload; press the control | The control reads "Version 1.1.0 · draft"; the list has the draft with "Page three", then "Version 1.0.0" with "Installed"; nowhere "Not published" |
| 9 | Pick "Version 1.0.0" | The panel shows `two`; "Back to version 1.1.0" shows |
| 10 | Reload and read the whole Conversation beside the studio (everything outside the region "Playbook"), scrolled from top to bottom. The second analysis was removed in step 7 | No line that reads "Version" followed by a whole number ("Version 2", "Version 3"), for any analysis, removed ones included |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py line clean
```
