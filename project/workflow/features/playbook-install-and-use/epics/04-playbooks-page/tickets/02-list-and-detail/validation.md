# Validation 02 · The Playbooks page: list and detail

Feature: `playbook-install-and-use` · Epic: `04-playbooks-page` · Ticket: `02-list-and-detail`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. It never starts, stops or kills a server, a container or a process.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5474` prints `200`.

This validation is read-only: it installs and removes nothing. Another validation may install or remove `example-lab-reports-by-status` while this one runs, so the steps accept either state for that playbook and are strict only about `example-missing-data`, which nobody installs.

## Preconditions

- Run every command in one shell after: `cd /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use && source /home/andres/Helios/titration/.claude/toolchain/env.sh; T=http://localhost:5462; O='X-Organization-Id: northgate-health'`.
- `curl -s -H "$O" $T/playbooks` answers 200 with exactly two playbooks, ids `example-lab-reports-by-status` and `example-missing-data`. Keep the answer as **LIST**: for each, its `name`, `topic`, `analyses` and the order.
- `curl -s -H "$O" $T/playbooks/example-missing-data` answers 200. Keep it as **MISSING**: `name`, `madeBy`, `version`, `topic`, `summary`, `questions`, `pieces`, `requirements`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5474/playbooks` | The heading "Playbooks"; under it the exact text "Ready-made analyses and reports on one topic, built with clinical experts. The Assistant uses the ones you install whenever a question fits."; a button "New playbook" that is disabled |
| 2 | Read the address of the page | `http://localhost:5474/playbooks/<id>` where `<id>` is the id of the first playbook of LIST |
| 3 | Read the filter above the list | Three items in this order: All, Installed, Available, each followed by a number. All is 2. Installed is 0 or 1. Installed plus Available is 2 |
| 4 | Read the rows of the list | Two rows in the order of LIST. Each shows the playbook's `name` and under it `<topic> · 1 analysis` (or `<topic> · N analyses` when `analyses` is N, more than 1; the topic alone when it is 0). The word "report" is in neither row |
| 5 | Read the tag of each row | The row of `example-missing-data` says "1 thing missing". The other row says "Ready to install", "Installing" or "Installed" |
| 6 | Read which row is marked selected and the title of the detail | The first row is selected and the detail's title is its `name` |
| 7 | Open `http://localhost:5474/playbooks/example-missing-data` | The row of MISSING is marked selected. The detail shows MISSING's `name` and, under it, `<madeBy> · v<version> · <topic>` with MISSING's values |
| 8 | Read the action at the right of the detail's name | A button "Install" that is disabled, with the text "Your data is missing 1 thing" next to it |
| 9 | Read the detail under the name | MISSING's `summary`; the title "Questions it answers" followed by every text of MISSING's `questions`; the title "What is inside" followed by one line per entry of MISSING's `pieces` showing its name |
| 10 | Read the section "What it needs from your data" | Beside the title: "N of M available", where M is the number of MISSING's `requirements` and N is M minus 1. One line per requirement with its `label`. Exactly one line has a note that starts with "Not in your data yet."; every other line's note is "Available". The text "receiving" is not on the page |
| 11 | Click "Installed" in the filter | The address is still `http://localhost:5474/playbooks/example-missing-data`; the row of MISSING is not in the list; the detail still shows MISSING's `name` |
| 12 | Click "Available" in the filter | The row of MISSING is in the list |
| 13 | Click "All" in the filter | Two rows |
| 14 | Type MISSING's full `name` in the field "Search playbooks" | The list shows the row of MISSING. (If the other playbook's name contains MISSING's whole name it shows too; otherwise it is the only row) |
| 15 | Replace the search text with `zzqx-no-such-playbook` | No row; the text "No playbook matches this search"; the detail still shows MISSING's `name` |
| 16 | Open `http://localhost:5474/playbooks/zzqx-no-such-playbook` | The detail says "This playbook does not exist." with a link "All playbooks"; the list still has two rows and none is selected |
| 17 | In the shell: `pnpm --filter @titration/web exec vitest run src/shell/PlaybooksPage.test.tsx src/shell/router.test.ts --reporter=verbose` | Exit code 0, no failed test. The output lists as passed: "shows No playbooks yet when the catalog is empty", "shows placeholder rows while the list loads", "shows that the list could not be loaded and reads it again on Try again", "selects the first playbook on entry and puts its id in the address", "says a playbook does not exist at an unknown id", "tags a playbook that was not checked as Not checked with Install disabled", "reads the list and the detail for the Organization of the session" |

Acceptance covered: 1 by step 1; 2 by steps 3 and 4; 3 by step 5; 4 by steps 2, 6 and 7; 5 by steps 7 and 9; 6 by steps 8 and 10; 7 by steps 11 to 15; 8, 9 and 10 by step 17 (the states a healthy stack cannot produce, the Organization of the requests and the routes are proved by those tests).

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
