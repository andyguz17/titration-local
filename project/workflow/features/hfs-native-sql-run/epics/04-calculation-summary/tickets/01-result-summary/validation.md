# Validation 01 · titration works the summary of a result out and answers it

Feature: `hfs-native-sql-run` · Epic: `04-calculation-summary` · Ticket: `01-result-summary`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Addresses, shell variables and recipes: /home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/validation-common.md.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Preconditions

- A (page analysis `A1`, with `<ticket>` = `rs`).

## Steps

The calculation `big` is the Python body `{"language":"python","code":"import pandas as pd\nrows = [{\"i\": n, \"g\": (\"a\" if n < 300 else (\"b\" if n < 450 else None)), \"d\": \"2025-01-%02d\" % (n % 28 + 1)} for n in range(500)]\noutput(\"result\", pd.DataFrame(rows))","parameters":[],"reads":[]}`.

| # | Do | Expect |
|---|---|---|
| 1 | W with `big` and that body; R (note `Q1`); G with `Q1`, saved to `/tmp/val-rs-q1.json` | `Q1` ends `ok` with `"rowCount":500` |
| 2 | In `/tmp/val-rs-q1.json`, read the `summary` of the result | A list of three items named `i`, `g` and `d`, in that order |
| 3 | Read the item `i` | `empty` 0, `distinct` 500, `min` 0, `max` 499, `mean` 249.5; no `mostCommon` |
| 4 | Read the item `g` | `empty` 50, `distinct` 2; `mostCommon` is `a` with count 300 and then `b` with count 150; no `min`, `max` or `mean` |
| 5 | Read the item `d` | `empty` 0, `distinct` 28, `from` `2025-01-01`, `to` `2025-01-28` |
| 6 | W with `none` and `{"language":"python","code":"import pandas as pd\noutput(\"result\", pd.DataFrame({\"i\": []}))","parameters":[],"reads":[]}`; R (note `Q2`); G with `Q2` | `ok` with `"rowCount":0`; its `summary` has one item `i` with `empty` 0 and `distinct` 0 |
| 7 | W with `boom` and `{"language":"python","code":"raise ValueError(\"val\")","parameters":[],"reads":[]}`; R (note `Q3`); G with `Q3` | A failed status; the result has no `summary` |
| 8 | R with `big` again (the same parameters); G with the id it returns | The id is `Q1` and the `summary` is the one of step 2 |
| 9 | `curl -s "$T/analyses/A1/calculation-results/Q1/rows?offset=200&limit=50" "${H[@]}"` | 50 rows, the first with `"i":200`; no `summary` in this answer |
| 10 | `cd $W && grep -c '"summary"' services/titration/openapi/titration.json` | 1 or more |
| 11 | `cd $W/services/titration && source /home/andres/Helios/titration/.claude/toolchain/env.sh && dotnet test Titration.Tests --filter "FullyQualifiedName~Calculation" 2>&1 \| tail -3` | The run ends with 0 failed and more than 0 passed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE "${H[@]}" $T/analyses/A1 -o /dev/null; rm -f /tmp/val-rs-*.json
```
