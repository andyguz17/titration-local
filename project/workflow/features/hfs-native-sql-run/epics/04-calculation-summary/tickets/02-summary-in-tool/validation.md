# Validation 02 · `titration_run_calculation` answers the summary

Feature: `hfs-native-sql-run` · Epic: `04-calculation-summary` · Ticket: `02-summary-in-tool`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Addresses, shell variables and recipes: /home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/validation-common.md.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5360/health` prints `200`.

## Preconditions

- A (page analysis `A1`, with `<ticket>` = `st`).
- W with `big` and `{"language":"python","code":"import pandas as pd\noutput(\"result\", pd.DataFrame({\"i\": list(range(500)), \"g\": [\"a\"] * 300 + [\"b\"] * 200}))","parameters":[],"reads":[]}` answered a 2xx status.
- W with `boom` and `{"language":"python","code":"raise ValueError(\"val\")","parameters":[],"reads":[]}` answered a 2xx status.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | M `initialize`; M with `{"jsonrpc":"2.0","id":2,"method":"tools/list"}`; read the entry `titration_run_calculation` | Its `description` contains the word `summary` and still says the rows are at most 50 |
| 2 | M with a `tools/call` of `titration_run_calculation` for analysis `A1`, calculation `big` and no parameters; if the result says `queued` or `running`, send the same call again, at most 5 times | `isError` is not true; the result says the calculation is finished with 500 rows |
| 3 | In that result's data, count the rows and read the summary | 50 rows; a summary with two items, `i` and `g` |
| 4 | Read the summary items | `i`: `min` 0, `max` 499, `distinct` 500; `g`: `mostCommon` is `a` with 300 and then `b` with 200 |
| 5 | M with a `tools/call` of `titration_run_calculation` for calculation `boom` (again at most 5 times while `queued` or `running`) | The result says it failed and names a reason; it has no summary |
| 6 | `cd $W && source /home/andres/Helios/titration/.claude/toolchain/env.sh && pnpm --filter @titration/mcp test 2>&1 \| tail -5` | The run ends with 0 failed |
| 7 | `cd $W && grep -c -i "summary" services/mcp/README.md` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE "${H[@]}" $T/analyses/A1 -o /dev/null
```
