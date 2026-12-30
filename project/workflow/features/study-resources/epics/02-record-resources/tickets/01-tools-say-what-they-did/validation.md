# Validation 01 · The tools say what they made, replaced, reused and read

Feature: `study-resources` · Epic: `02-record-resources` · Ticket: `01-tools-say-what-they-did`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: GET http://localhost:5374 answers 200 and GET http://localhost:3200/health answers 200 with `study.record` `"on"`.

## Preconditions

- Take the MCP address and the way to call a tool from `services/mcp/README.md` (the service answers on http://localhost:5360).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Call `titration_list_views` on http://localhost:5360 for the Organization of the sample data | every view has `origin` (`product`, `playbook` or `assistant`) and `kind` (`view` or `sql-view`) |
| 2 | Call `titration_create_view` with a ViewDefinition named `study_check_tools_a` over Patient with the columns `id` and `gender` | `data.view.name` is `study_check_tools_a` and `data.repeats` is null or the name of an existing view over Patient that has both columns |
| 3 | Call `hfs_run_sql` with `select count(*) from study_check_tools_a` | `data.reads` holds one entry with `name` `study_check_tools_a` and `kind` `view` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
