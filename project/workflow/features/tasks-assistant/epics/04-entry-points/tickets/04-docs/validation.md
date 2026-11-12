# Validation 04 · The decisions in the Tasks brief and the roadmap

Feature: `tasks-assistant` · Epic: `04-entry-points` · Ticket: `04-docs`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/tasks-assistant.
```

Ready when: the folder exists.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c "2026-11-12" /home/andres/Helios/titration/.claude/worktrees/tasks-assistant/docs/design/modules/07-tasks/brief.md` | A number greater than 0 |
| 2 | `grep -n "propose_tasks\|propose_task_edit" /home/andres/Helios/titration/.claude/worktrees/tasks-assistant/docs/design/modules/07-tasks/brief.md /home/andres/Helios/titration/.claude/worktrees/tasks-assistant/docs/modules/07-tasks/tasks-assistant/brief.md` | Nothing, or only lines that say these tools are not built (replaced by the confirmation of a Plan) |
| 3 | `grep -n "waiting in the conversation" /home/andres/Helios/titration/.claude/worktrees/tasks-assistant/docs/design/modules/07-tasks/brief.md /home/andres/Helios/titration/.claude/worktrees/tasks-assistant/docs/modules/07-tasks/tasks-assistant/brief.md` | Nothing, or only lines that say the sentence was removed |
| 4 | `grep -n "#204" /home/andres/Helios/titration/.claude/worktrees/tasks-assistant/ROADMAP.md` | A line under the Shipped section; no line saying the pull request is open |
| 5 | `grep -n "tasks-assistant\|Assistant on tasks" /home/andres/Helios/titration/.claude/worktrees/tasks-assistant/ROADMAP.md` | At least one line, in the Now section |
| 6 | `grep -c "^| 195 \|^| 196 " /home/andres/Helios/titration/.claude/worktrees/tasks-assistant/docs/design/05-pending.md` | `2` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
