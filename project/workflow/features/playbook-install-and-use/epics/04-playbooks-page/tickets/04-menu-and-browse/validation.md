# Validation 04 · The menu entry and Browse playbooks

Feature: `playbook-install-and-use` · Epic: `04-playbooks-page` · Ticket: `04-menu-and-browse`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. It never starts, stops or kills a server, a container or a process.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5474` prints `200`.

This validation is read-only: it installs and removes nothing and creates no Conversation.

## Preconditions

- Run every command in one shell after: `cd /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use && source /home/andres/Helios/titration/.claude/toolchain/env.sh`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5474/tasks` | The menu on the left lists New conversation, Search, Library, Playbooks, Tasks; "Tasks" is the current item |
| 2 | Click "Playbooks" in the menu | The address becomes `http://localhost:5474/playbooks/<id>` with an id after `/playbooks/`; the heading "Playbooks" shows; in the menu "Playbooks" is the current item (`aria-current="page"`) and "Tasks" is not |
| 3 | Open `http://localhost:5474/playbooks/example-missing-data` | In the menu "Playbooks" is the current item |
| 4 | Click "Library" in the menu | The address is still `http://localhost:5474/playbooks/example-missing-data`; the item "Library" is `aria-disabled` |
| 5 | Open `http://localhost:5474/` | The heading "No playbooks yet"; a link "Browse playbooks" that is not disabled; in the composer a button "No playbooks" that is disabled |
| 6 | Click "Browse playbooks" | The address becomes `http://localhost:5474/playbooks/<id>` with an id after `/playbooks/`; the heading "Playbooks" shows; in the menu "Playbooks" is the current item |
| 7 | In the shell: `pnpm --filter @titration/web exec vitest run src/shell/AppSidebar.test.tsx src/shell/router.test.ts src/shell/StartPage.test.tsx --reporter=verbose` | Exit code 0, no failed test |

Acceptance covered: 1 by steps 2 and 3; 2 by step 4; 3 by steps 5 and 6; 4 by step 5; 5 by step 7.

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
