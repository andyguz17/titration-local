# Validation 03 · Install, Remove and Try it now

Feature: `playbook-install-and-use` · Epic: `04-playbooks-page` · Ticket: `03-install-remove-and-try-it`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. It never starts, stops or kills a server, a container or a process.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Run alone: the orchestrator runs the validations that install a sample one at a time.

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5474` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3300/health` prints `200`.

## Preconditions

- Run every command in one shell after: `cd /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use && source /home/andres/Helios/titration/.claude/toolchain/env.sh; T=http://localhost:5462; O='X-Organization-Id: northgate-health'; P=example-lab-reports-by-status`.
- The sample used is `example-lab-reports-by-status`, through the page. Step 1 makes sure it is not installed.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -o /dev/null -w '%{http_code}' -X DELETE -H "$O" $T/playbooks/$P/install` | `204` |
| 2 | `curl -s -H "$O" $T/playbooks/$P` | 200 with `state` `ready`. Keep its `name` as **NAME** and its `questions` as **QUESTIONS** (at least one) |
| 3 | Open `http://localhost:5474/playbooks/example-lab-reports-by-status` | The detail's title is NAME; a button "Install" that is enabled; the title "Questions it answers" over the texts of QUESTIONS; the row NAME is tagged "Ready to install". Keep the numbers beside Installed and Available as **I** and **A** |
| 4 | Click "Install" | No dialog asks anything. The detail comes to show "Installed just now" and a button "Remove"; there is no "Install" button |
| 5 | Read the detail under the summary | The title "Try it now" over the texts of QUESTIONS; the title "Questions it answers" is not on the page |
| 6 | Read the list and the filter | The row NAME is tagged "Installed"; Installed is I + 1; Available is A − 1; All is 2 |
| 7 | `curl -s -H "$O" $T/playbooks/$P` | `state` is `installed` |
| 8 | Click the first question under "Try it now" | The address becomes `http://localhost:5474/conversations/<id>`, and the first message of the Conversation is the first text of QUESTIONS, word for word |
| 9 | Go back with the browser | The address is `http://localhost:5474/playbooks/example-lab-reports-by-status`; the detail shows "Remove" and "Try it now"; the text "Installed just now" is not on the page; the row NAME is tagged "Installed" |
| 10 | Click "Remove" | No dialog asks anything. The detail comes to show an enabled "Install" button and the title "Questions it answers"; "Remove" and "Try it now" are not on the page |
| 11 | Read the list and the filter | The row NAME is tagged "Ready to install"; Installed is I; Available is A |
| 12 | `curl -s -H "$O" $T/playbooks/$P` | `state` is `ready` |
| 13 | In the shell: `pnpm --filter @titration/web exec vitest run src/shell/PlaybooksInstall.test.tsx --reporter=verbose` | Exit code 0, no failed test. The output lists as passed: "shows Installing… and tags the row Installing while the install runs", "shows Not installed and enables Install again after 409 view-name-taken", "shows Not installed and enables Install again after 502 views-not-made", "reads the list and the detail again after 409 requirements-not-met", "shows that the data could not be checked after 503 requirements-unchecked", "shows that the data could not be checked for a playbook that is unchecked", "Check again reads the list with fresh=true and then the detail", "removes at once without asking", "shows Not removed when Remove fails", "starts a Conversation with the question picked under Try it now", "sends install and remove for the Organization of the session" |

Step 13 is offline: the installing, failure and unchecked states cannot be produced on a healthy stack, so the named component tests prove them.

Acceptance covered: 1 by steps 3 to 7; 2 by step 8; 3 by step 9; 4 by steps 10 to 12; 5 and 6 by step 13 (and steps 4 and 5 for the texts a healthy stack shows).

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). Run it also after a failed step. The Conversation that step 8 opened stays in the slot's own data; it is removed with the slot's volumes.

```sh
curl -s -o /dev/null -w '%{http_code}\n' -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5462/playbooks/example-lab-reports-by-status/install
```
