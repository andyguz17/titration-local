# Validation 03 · READMEs say how views are read, made and found

Feature: `views-made-by-the-assistant` · Epic: `03-end-to-end` · Ticket: `03-readmes`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant after `source /home/andres/Helios/titration/.claude/toolchain/env.sh`.
```

Ready when: `git -C /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant status` answers.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c -e GetDataShape -e GetResourceShape -e CreateView /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant/services/titration/README.md` | 3 or more |
| 2 | `grep -c -e 'Analyses__ShapeSampleSize' -e 'Analyses__ShapeValuesPerElement' /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant/services/titration/README.md` | 2 or more |
| 3 | `grep -o -e titration_get_data_shape -e titration_get_resource_shape -e titration_create_view /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant/services/mcp/README.md \| sort -u \| wc -l` (the tools share one table row: count distinct names, not lines) | `3` |
| 4 | `grep -o -e hfs_get_view_definition -e hfs_run_sql /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant/services/mcp/README.md \| sort -u \| wc -l` | `2` |
| 5 | `grep -n 'fhir-load load' /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant/packages/fhir-load/README.md` | The line shows `--url http://localhost:5170` |
| 6 | `grep -c 'localhost:5171' /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant/packages/fhir-load/README.md` | `0` |
| 7 | `grep -c '0037' /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant/services/titration/README.md` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
