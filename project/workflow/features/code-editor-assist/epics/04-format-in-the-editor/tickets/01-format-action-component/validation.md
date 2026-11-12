# Validation 01 · The Format action of the code editor

Feature: `code-editor-assist` · Epic: `04-format-in-the-editor` · Ticket: `01-format-action-component`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/code-editor-assist.
```

Ready when: the worktree folder exists and `pnpm --version` prints a version.

## Preconditions

- none

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui check` | exit code 0 |
| 2 | `pnpm --filter @helios/ui test -- code-editor` | exit code 0; the summary lists tests whose names contain "Format" and none failed |
| 3 | `grep -rc "Not formatted · syntax error on line\|Could not format · try again" packages/ui/src/components/code-editor/ | grep -v ":0" | wc -l` | 1 or more |
| 4 | `grep -rl "CodeEditorFormat" packages/ui/src/code.ts packages/ui/src/components/code-editor/code-editor.stories.tsx` | both files are printed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
