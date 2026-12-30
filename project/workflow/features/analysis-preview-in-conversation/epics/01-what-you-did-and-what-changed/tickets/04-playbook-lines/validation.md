# Validation 04 · The lines of the playbook studio move to the list

Feature: `analysis-preview-in-conversation` · Epic: `01-what-you-did-and-what-changed` · Ticket: `04-playbook-lines`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:6074` prints `200`. The browser is 1440 px wide.

## Preconditions

- **Make an analysis**: open the web, start a new conversation, send "How are we doing on tests pending at discharge?" and wait until the turn ends and the page is drawn on the right (up to 10 minutes). If the Assistant asks something, take its first suggestion. Use your own new conversation; other validators work at the same time.
- The id of the conversation is the last part of the address of the page; `CONV` stands for `curl -s -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' http://localhost:3900/conversations/<id>`.
- Save the analysis with Save to Library before step 1.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | In the menu of the analysis choose Save as playbook, and wait for the studio | a list line "Making a playbook from" followed by the name of the analysis, with a check |
| 2 | Reload the page | the same line, once |
| 3 | In the worktree: `grep -rn 'ThreadStatus' apps/web/src packages/ui/src \| wc -l` (type a plain pipe) | `0` |
| 4 | In the worktree: `pnpm --filter @titration/web test` | exit 0, no failed test |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
