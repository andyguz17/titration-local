# Validation 03 · Problems in the editor: marks, message and actions

Feature: `code-editor-assist` · Epic: `06-problems-in-the-code` · Ticket: `03-problems-component`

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
| 1 | `pnpm --filter @helios/ui check` | exit code 0 |
| 2 | `pnpm --filter @helios/ui test -- code-editor` | exit code 0; the summary lists tests whose names contain "problem" and none failed |
| 3 | `grep -rc "Ctrl+. for actions" packages/ui/src/components/code-editor/ | grep -v ":0" | wc -l` | 1 or more |
| 4 | `grep -c "CodeEditorProblems" packages/ui/src/code.ts` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
