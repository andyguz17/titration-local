# Validation 03 · Documentation and the roadmap line

Feature: `code-editor-assist` · Epic: `07-suggestions` · Ticket: `03-docs-and-roadmap`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/code-editor-assist.
```

Ready when: the worktree folder exists.

## Preconditions

- none

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -n "#115" ROADMAP.md` | exactly one line, and it sits below the "Shipped" heading (its line number is greater than the line number printed by `grep -n "Shipped" ROADMAP.md | head -1`) and above the "Next" heading if Shipped comes first, or otherwise within the Shipped section |
| 2 | `grep -c "CodeEditorFormat" .agents/skills/ui/SKILL.md` | 1 or more |
| 3 | `grep -c "/code/format\|/code/diagnose\|code-resources\|CodeTools" services/titration/README.md` | 4 or more |
| 4 | `grep -ci "problems\|suggestions" packages/ui/README.md` | 2 or more |
| 5 | `grep -rci "only what the artboards colour" packages/ui/README.md packages/ui/src/components/code-editor/engines/codemirror.tsx` | every file reports 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
