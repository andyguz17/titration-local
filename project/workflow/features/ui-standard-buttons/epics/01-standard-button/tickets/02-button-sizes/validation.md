# Validation 02 · The six sizes of the button

Feature: `ui-standard-buttons` · Epic: `01-standard-button` · Ticket: `02-button-sizes`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900, Storybook http://localhost:6906.

Ready when: `GET http://localhost:6074` answers 200.

## Preconditions

- A playbook that is not installed is listed on Playbooks.
- An analysis open on the right of a conversation. Create it: open http://localhost:6074, type `How many patients are there by gender?` in the composer and send it; wait up to 5 minutes until the answer ends and an analysis is shown on the right. If the analysis is shown as a row in the conversation, click the row so it opens on the right.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:6074. Run the probe: one `browser_evaluate` call whose function is the whole content of `/home/andres/Helios/titration/.claude/workflow/features/ui-standard-buttons/probe.js` | For every entry of `buttons` whose `size` is not the one without a box and whose name does not contain `Send`: if `width` equals `height` the value is 32, 28 or 24; otherwise `height` is 30, 28 or 26 |
| 2 | Click Playbooks in the menu. Run the probe | Same rule holds for every entry. The entry whose name contains `Install` inside a row has `height` 26 |
| 3 | Open a playbook that is not installed. Run the probe | Same rule holds. The `Install` entry under the title has `height` 30 |
| 4 | Click Library in the menu. Run the probe | Same rule holds |
| 5 | Open the conversation of the precondition with its analysis on the right. Run the probe | Same rule holds |
| 6 | Open `http://localhost:6074/admin/credentials`. Run the probe | Same rule holds |
| 7 | Open `http://localhost:6906/index.json`, take every story id that starts with `components-button--`, open each as `http://localhost:6906/iframe.html?id=<id>&viewMode=story`, run the probe and collect, over all the stories, the distinct `height` of entries with text and of square entries | Text heights: a subset of 30, 28, 26 that contains all three. Square sizes: a subset of 32, 28, 24 that contains all three. Entries of the size without a box are left out |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
