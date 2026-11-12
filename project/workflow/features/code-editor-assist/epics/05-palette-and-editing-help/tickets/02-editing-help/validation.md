# Validation 02 · Editing help: brackets, quotes, indentation, folding

Feature: `code-editor-assist` · Epic: `05-palette-and-editing-help` · Ticket: `02-editing-help`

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
| 1 | `pnpm --filter @helios/ui test -- code-editor` | exit code 0 |
| 2 | Open `http://localhost:5574`, analysis A, Editor, a Chart block, Code. Click at the end of line 1 (after `{`) | two elements carry the matching-bracket style: the `{{` of line 1 and the `}}` of the last line |
| 3 | Find a line that opens a multi-line object or array and press the button named "Fold" by its line number | the following lines disappear, the line shows a chip whose text ends with `lines`, the button is now named "Unfold", and the next visible line number is larger than the previous one plus one |
| 4 | Press "Unfold" | the lines are back |
| 5 | Select a Compute block, Code; put the caret at the end of the last line, press Enter and type `foo(` | the line reads `foo()` |
| 6 | Press Backspace once | the line reads `foo` |
| 7 | Type `:` then press Enter and type `x` | the new line starts with 4 spaces before `x` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Discard the unsaved changes of analysis A.
```
