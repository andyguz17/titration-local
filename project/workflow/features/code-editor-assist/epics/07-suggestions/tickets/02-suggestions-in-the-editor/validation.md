# Validation 02 · Suggestions in the editor, per language

Feature: `code-editor-assist` · Epic: `07-suggestions` · Ticket: `02-suggestions-in-the-editor`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5574` prints 200 and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` prints 200

## Preconditions

- An analysis with a Query block, a Compute block and a Chart block exists: `curl -s http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` lists the seeded samples; use the first one whose blocks include the three types and note its id as A (open `http://localhost:5574`, Analyses, that analysis, Editor).
- Analysis A has a completed run.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui test -- code-editor` | exit code 0 |
| 2 | Open `http://localhost:5574`, analysis A, Editor, a Query block, Code. Put the caret at the end of the last line, press Enter and type `from ` (with the space) | a list opens under the caret with the label `Views` and 1 or more names; the first is selected |
| 3 | Press Esc | the list closes; the line reads `from ` |
| 4 | Type the first two letters of a view name shown before, then press Enter | the line reads `from <that view name>` |
| 5 | Type ` cea` then Enter and `where cea.` | a list labelled `Columns of <that view name>` shows column names, each with a type at the right |
| 6 | Select a Compute block that is not the first block, Code; on a new line type `y = ctx.read("` | a list shows `Outputs of earlier blocks` with 1 or more items whose detail starts with `table · block` and then `Views` |
| 7 | Select a Chart block, Code; click just after the opening quote of the value of `"datasetId"`, delete the value's text and press Ctrl+Space | a list labelled `Tables of earlier blocks` shows 1 or more names |
| 8 | In the Query block, on a new line type `select 1 +` and then a letter | no list opens |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Discard the unsaved changes of analysis A.
```
