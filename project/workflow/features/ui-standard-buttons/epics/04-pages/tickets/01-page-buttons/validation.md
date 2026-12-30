# Validation 01 · No page with a button of its own

Feature: `ui-standard-buttons` · Epic: `04-pages` · Ticket: `01-page-buttons`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900, Storybook http://localhost:6906.

Ready when: `GET http://localhost:6074` answers 200.

## Preconditions

- A saved analysis in the Library: create an analysis as in the conversation (`How many patients are there by gender?`, wait for the analysis on the right) and click `Save to Library`.
- A playbook listed on Playbooks.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:6074, click Library in the menu and open the saved analysis. Run the probe: one `browser_evaluate` call whose function is the whole content of `/home/andres/Helios/titration/.claude/workflow/features/ui-standard-buttons/probe.js` | `corners` is empty. For every entry of `buttons` that is not the link without a box and not `Send`: a square is 32, 28 or 24; otherwise `height` is 30, 28 or 26 |
| 2 | Double click the name of the analysis. One `browser_evaluate` returning the tag of `document.activeElement` and its `borderTopLeftRadius` as a number | `INPUT` (or `TEXTAREA`) and 4 or less. Press Escape |
| 3 | Open the list of conversations from the menu. Run the probe | Same rule as step 1 holds for every entry of `buttons`; none has a `height` or `width` of 22 |
| 4 | Click Playbooks in the menu and open a playbook. Run the probe | Same rule as step 1 holds for every entry |
| 5 | Open `http://localhost:6074/admin/credentials`. Run the probe | Same rule as step 1 holds for every entry; `corners` is empty |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
