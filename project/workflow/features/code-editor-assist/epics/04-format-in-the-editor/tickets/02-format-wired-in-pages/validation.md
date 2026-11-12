# Validation 02 · Format wired in Analysis, Transforms and CDS Hooks

Feature: `code-editor-assist` · Epic: `04-format-in-the-editor` · Ticket: `02-format-wired-in-pages`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5574` prints 200 and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` prints 200

## Preconditions

- An analysis with a Query block, a Compute block and a Chart block exists: `curl -s http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` lists the seeded samples; use the first one whose blocks include the three types and note its id as A (open `http://localhost:5574`, Analyses, that analysis, Editor).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5574`, analysis A, Editor; select a Query block, press Code; select all the code, type `select a,b from encounters where a=1 and b=2`; press Format | the code occupies 3 or more numbered lines; the bar shows `Edited by you · not run yet` and a `Run block` button |
| 2 | Press Format again | the code and the bar do not change |
| 3 | Select a Compute block, press Code, put the caret at the end of the last line, press Enter, type `x=1`, press Shift+Alt+F | the new line reads `x = 1` |
| 4 | Select a Chart block, press Code, delete the final `}` and press Format | the code is unchanged; the bar shows text starting with `Not formatted · syntax error on line` |
| 5 | Select a Commentary block and press Code | the bar shows `Copy` and no `Format` button |
| 6 | Open `http://localhost:5574/data/transforms`, open a transform that has a draft or create a draft with New version; in its code type `def transform(record,context):return record` in place of the code and press Format | the code occupies 2 or more lines and the first reads `def transform(record, context):` |
| 7 | Open `http://localhost:5574` CDS Hooks, New hook, reach the step that shows the Python editor | the bar shows `Copy` then `Format` |
| 8 | Reload analysis A without saving | the edits of steps 1 to 4 are gone or offered as unsaved changes exactly as before this feature; nothing was saved by Format |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Discard the unsaved changes of analysis A and the transform draft created in step 6.
```
