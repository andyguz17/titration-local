# Validation 02 · Copy of the Data segment when there are no views

Feature: `views-made-by-the-assistant` · Epic: `03-end-to-end` · Ticket: `02-no-views-copy`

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
| 1 | `grep -rn 'No views yet' /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant/apps/web/src --include=*.ts --include=*.tsx \| grep -v test` | One line, in `pages/analyses/views.ts`, whose text is exactly `No views yet.` |
| 2 | `grep -rn 'Views arrive in HFS' /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant/apps/web/src \| wc -l` | `0` |
| 3 | `grep -c 'Views are not available right now.' /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant/apps/web/src/pages/analyses/views.ts` | `1` |
| 4 | `tail -1 /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant/docs/design/05-pending.md \| cut -c1-12` | Starts with `\| 271 \|` |
| 5 | `tail -1 /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant/docs/design/05-pending.md \| grep -c -e 'No views yet' -e 'ADR 0037'` | `1` |
| 6 | `cd /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant && source /home/andres/Helios/titration/.claude/toolchain/env.sh && pnpm --filter @titration/web test 2>&1 \| tail -5` | The run ends with 0 failed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
