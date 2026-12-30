# Validation 04 · The studio with tabs

Feature: `playbook-studio-tabs` · Epic: `02-tabs` · Ticket: `04-tabs-and-panel`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:6074` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3900/health` prints `200`.

## Preconditions

- `PB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py`. Type it in full. It makes and reads test data; run it without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- `PB tabs new`, then `PB tabs add "Time to result after discharge"` and `PB tabs add "Pending tests by service"`.
- "The tabs" are the list of tabs inside the region named "Playbook", without the views of the header.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open the studio's address | Three tabs in order: the analysis of the playbook's name, "Time to result after discharge", "Pending tests by service"; then a button "Ask for another analysis". The first is open and the panel shows `one` |
| 2 | Press the second tab | It is selected; the panel shows `added`; the playbook's name in the header is the same |
| 3 | Press "Ask for another analysis" | The message box has the focus and its placeholder reads "Describe the analysis to add"; no new message in the Conversation |
| 4 | Run `PB tabs add "Never resulted"`, then the same with `"Follow-up documented"`, `"Send-out tests"`, `"Results after seven days"`; reload | Four tabs, then "3 more", then "Ask for another analysis", all at the same height |
| 5 | Press "3 more" | A menu with three names. Together with the four tabs they are the seven analyses |
| 6 | Press Escape, press the first tab, press "3 more" and pick "Send-out tests" | "Send-out tests" is the fourth tab and selected; the button still reads "3 more" |
| 7 | Reload | "Send-out tests" is still the fourth tab and selected |
| 8 | Press "3 more" | "Never resulted" is in the menu and "Send-out tests" is not |
| 9 | `PB tabs write 1 tall --long`; reload; press the first tab; scroll the analysis to its end with the mouse wheel over it | The tabs and the header have not moved; evaluating `document.scrollingElement.scrollTop` gives `0` |
| 10 | `PB tabs call DELETE /playbook-drafts/{D}/pieces/{1}`; reload | `200`; the first tab is now "Time to result after discharge" and there is "2 more" |
| 11 | Read the whole panel | No "Add an analysis", no "Analysis · version" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py tabs clean
```
