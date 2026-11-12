# Validation 02 · Select a mark and ask about it

Feature: `analysis-chart-kinds` · Epic: `05-editor-draws-and-selects` · Ticket: `02-select-a-mark`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100, Storybook http://localhost:6106.
```

Ready when: `GET http://localhost:5274` answers 200.

## Preconditions

- "Chart kinds sample" has a finished run with no failed block (create it as in `05-editor-draws-and-selects/01-editor-document-run`, Preconditions); A is the analysis id.
- The Assistant is on: `curl -s http://localhost:3100/health` contains `"configured":true` and `"database":"available"`. The key comes from the stack; never print it.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Navigate to `http://localhost:5274/analyses/A/editor` at 1280 px; wait up to 30 s for `Stays by week`; click the mark whose accessible name contains `W05` inside the block `Stays by week` | A button whose name starts with `Ask about` and contains `W05` is shown |
| 2 | Click that button | The Assistant dock opens with a chip containing `W05`, the heading `Ask about this point` and the starters `Explain this point`, `Rows behind it`, `Why it changed`, `Annotate` |
| 3 | Close the dock (Control+j). In `Admissions by weekday and hour`, click the mark whose accessible name contains `Mon` and `08` | A button whose name starts with `Ask about` and contains `Mon` and `08` |
| 4 | In `Stay length by unit`, click the mark whose accessible name contains `ICU` | A button whose name starts with `Ask about` and contains `ICU` |
| 5 | In `Discharge steps`, click the mark whose accessible name contains `Discharge order` | A button whose name starts with `Ask about` and contains `Discharge order` |
| 6 | In `Stay length distribution`, click the first mark of the chart (the one whose accessible name contains the lowest bin start) | A button whose name starts with `Ask about` is shown |
| 7 | Reload the page; press Tab until focus is on a mark inside `Stays by week` (at most 60 presses; the focused element's accessible name contains `W`), then press Enter | A button whose name starts with `Ask about` is shown |
| 8 | In a shell in `/home/andres/Helios/titration/.claude/worktrees/analysis-chart-kinds`: `pnpm --filter @titration/web check; echo exit=$?`, `pnpm --filter @titration/web test; echo exit=$?`, `pnpm --filter @helios/ui check; echo exit=$?`, `pnpm --filter @helios/ui test; echo exit=$?` | All four end with `exit=0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
