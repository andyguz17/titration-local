# Validation 04 · Problems wired in the pages, with Change to and Fix with the Assistant

Feature: `code-editor-assist` · Epic: `06-problems-in-the-code` · Ticket: `04-problems-wired-with-actions`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5574` prints 200 and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` prints 200 and `curl -s http://localhost:3400/health` answers 200.

## Preconditions

- An analysis with a Query block, a Compute block and a Chart block exists: `curl -s http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` lists the seeded samples; use the first one whose blocks include the three types and note its id as A (open `http://localhost:5574`, Analyses, that analysis, Editor).
- Analysis A has a completed run.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5574`, analysis A, Editor, a Query block, Code. Double-click a column name that belongs to a view (for example in the select list) and type the same name with its last letter doubled. Wait 2 s | the typed name is underlined; a mark sits by its line number; the bar shows `1 problem` |
| 2 | Hover the underlined name | a tooltip shows `no such column: …` and `Ctrl+. for actions` |
| 3 | Click inside the name and press Ctrl+. | a menu shows the message, `Change to <the original name>` and `Fix with the Assistant` |
| 4 | Choose `Change to …`; wait 2 s | the name is the original one; no underline; the bar shows no problem count |
| 5 | Introduce the misspelling again, wait 2 s, right-click the underlined name and choose `Fix with the Assistant` | the Assistant panel shows a new turn whose text starts with `Fix this problem in` and contains `no such column` |
| 6 | Wait until the Assistant finishes (up to 180 s), then look at the block's code | the misspelled name is gone and the bar shows no problem count |
| 7 | Introduce the misspelling again, wait 2 s, and press Run block | the block runs: its result area shows a result or a failure from the service |
| 8 | Open `http://localhost:5574/data/transforms`, open or create a draft, replace its first line with `def transform(record, context)` (no colon); wait 2 s; hover the underline | a tooltip shows a message containing `Expected` and no `Ctrl+. for actions` text |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Discard the unsaved changes of analysis A and the transform draft.
```
