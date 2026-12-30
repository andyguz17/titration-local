# Validation 01 · The title edited in place

Feature: `saved-analysis-origin-and-name` · Epic: `04-rename-by-hand` · Ticket: `01-editable-title`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/saved-analysis-origin-and-name.
```

Ready when: `git -C /home/andres/Helios/titration/.claude/worktrees/saved-analysis-origin-and-name rev-parse --abbrev-ref HEAD` prints `feat/saved-analysis-origin-and-name`.

## Preconditions

- Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/saved-analysis-origin-and-name` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui test 2>&1 \| grep -E 'Tests +\|failed' \| tail -2` | Tests pass with no failure |
| 2 | `pnpm --filter @helios/ui check 2>&1 \| tail -3` | No error |
| 3 | `grep -n -i -E 'editing\|saving\|error' packages/ui/src/components/artifact/artifact-header.stories.tsx \| wc -l` | `3` or more |
| 4 | `grep -rn -i -E 'dblclick\|doubleClick\|dblClick' packages/ui/src/components/artifact/artifact.test.tsx \| wc -l` | `1` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
