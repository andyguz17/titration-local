# Validation 01 · The page tool formats what the Assistant writes

Feature: `code-editor-assist` · Epic: `03-assistant-deliveries-formatted` · Ticket: `01-page-tool-formats`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5574` prints 200 and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` prints 200 and `curl -s http://localhost:3400/health` answers 200.

## Preconditions

- An analysis with a Query block, a Compute block and a Chart block exists: `curl -s http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` lists the seeded samples; use the first one whose blocks include the three types and note its id as A (open `http://localhost:5574`, Analyses, that analysis, Editor).
- The analysis has run at least once so that a table output exists (press Run in the analysis if its blocks show no result).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5574`, open analysis A in the Editor, open the Assistant panel and send: `Add a line chart of the weekly pending rate after the last block.` Approve the plan when it asks. Wait until the Conversation says the step is done (up to 180 s) | a new Chart block is in the block list |
| 2 | Select the new chart block and press Code | the editor shows more than 5 numbered lines; line 1 is `{`; the second line starts with two spaces and a quoted key |
| 3 | Select a Query block, press Code, select all its code and type `select   *   from encounters` (three spaces between words); press Save version and confirm; reload the page; open the same block's code | the code reads `select   *   from encounters` with the three spaces |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the chart block added in step 1 (Block actions, Delete block) and restore the Query block from History if a version was saved.
```
