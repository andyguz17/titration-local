# Validation 01 · "Add block" at the foot of the Blocks list

Feature: `health-version-and-fixes` · Epic: `02-add-block` · Ticket: `01-add-block-footer`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: http://localhost:5274/analyses lists "Tests Pending at Discharge".

Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/health-version-and-fixes`.

## Preconditions

- The Northgate samples are seeded (the stack starts with them). "Tests Pending at Discharge" has at least one block.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5274/analyses and click "Tests Pending at Discharge"; make sure the Editor view is shown with the "Blocks" segment selected | The left list "Blocks and data" shows numbered block rows; note their count N |
| 2 | Look at the end of the Blocks list | A button "Add block" is the last element of the list |
| 3 | Click "Add block" | A menu opens with exactly five items, in order: Commentary, Query, Compute, Chart, Measure |
| 4 | Click "Commentary" | The menu closes; the list shows N+1 rows; the last row reads kind "Commentary" and is the selected row; the detail on the right shows the new block |
| 5 | Open the ⋯ menu of the selected (new) block, click "Delete block" and confirm in place | The list shows N rows again |
| 6 | In the analysis head open "History" and open the latest saved version (a read-only view with a notice that a version is being viewed) | The Blocks list has no "Add block" button |
| 7 | `pnpm --filter @titration/web exec vitest run src/pages/analyses/AnalysisBlockCommands.test.tsx -t "foot of the list" 2>&1 \| tail -6; pnpm --filter @titration/web exec vitest run src/pages/analyses/AnalysisBlockCommands.test.tsx -t "read-only" 2>&1 \| tail -6` | Each run reports `1 passed`, 0 failed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing (step 5 removed the added block)
```
