# Validation 02 · A test read that ran out of time keeps the view

Feature: `hfs-native-sql-run` · Epic: `02-long-calculations-and-views` · Ticket: `02-create-view-slow-read`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Addresses, shell variables and recipes: /home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/validation-common.md.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Preconditions

- The sample data of `validation-common.md` is loaded.
- This validator's views are named `val_sr_*`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | V with name `val_sr_patients`, resource `Patient` and columns `[{"name":"id","path":"id","description":"The patient id"}]` | Last line `201`; the body has `"checked":true` |
| 2 | V with name `val_sr_broken`, resource `Patient` and columns `[{"name":"x","path":"name.family.nothing.here()","description":"A path that cannot be read"}]` | The last line is a 4xx status; the body has a problem with code `not-answerable` or `invalid-definition` |
| 3 | `curl -s "${FH[@]}" "$F/ViewDefinition?name=val_sr_broken&_summary=count"` | `"total":0` |
| 4 | `cd $W && grep -c '"checked"' services/titration/openapi/titration.json` | 1 or more |
| 5 | `cd $W/services/titration && source /home/andres/Helios/titration/.claude/toolchain/env.sh && dotnet test Titration.Tests --filter "FullyQualifiedName~CreateViewTests" --logger "console;verbosity=normal" 2>&1 \| grep -i -E "passed.*(time\|timed\|slow\|unchecked\|not checked)" \| head -5; dotnet test Titration.Tests --filter "FullyQualifiedName~CreateViewTests" 2>&1 \| tail -3` | At least one passed test whose name speaks of the read running out of time; the run ends with 0 failed |
| 6 | M `initialize`; M with a `tools/call` of `titration_create_view` whose definition is the one of step 1 named `val_sr_tool` | `isError` is not true and the result text contains `val_sr_tool` |
| 7 | `cd $W && source /home/andres/Helios/titration/.claude/toolchain/env.sh && pnpm --filter @titration/mcp test 2>&1 \| tail -5` | The run ends with 0 failed |
| 8 | `cd $W && grep -n -i "checked\|out of time\|did not finish" services/titration/README.md \| head -3` | At least one line, in the section about views |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

The teardown of views of `validation-common.md` with prefix `val_sr_`.
