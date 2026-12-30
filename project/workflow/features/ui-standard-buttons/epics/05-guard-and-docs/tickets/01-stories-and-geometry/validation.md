# Validation 01 · Storybook shows the standard

Feature: `ui-standard-buttons` · Epic: `05-guard-and-docs` · Ticket: `01-stories-and-geometry`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900, Storybook http://localhost:6906.

Ready when: `GET http://localhost:6906/index.json` answers 200.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:6906/index.json`. List the ids that start with `components-button--` | The list is not empty and no id contains `inferred` |
| 2 | For every id that starts with `components-button--`, `components-iconbutton--` or `components-buttongroup--` (when one exists), open `http://localhost:6906/iframe.html?id=<id>&viewMode=story` and run the probe (`/home/andres/Helios/titration/.claude/workflow/features/ui-standard-buttons/probe.js` as one `browser_evaluate`) | For every story: `corners` is empty; `shadows` is empty; every entry of `buttons` that is not the link without a box is a square of 32, 28 or 24 or has a `height` of 30, 28 or 26 |
| 3 | In `http://localhost:6906/index.json` find the ids whose title contains `Geometry`; open each as `http://localhost:6906/iframe.html?id=<id>&viewMode=story` and read the page text | The page names the corners of a button, an input, a small control and a pill, and each reads `4px` (or `4 px`); no corner of those four reads 8, 9, 10 or 12 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
