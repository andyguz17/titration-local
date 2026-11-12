# Validation 01 · A disabled menu item says why

Feature: `analysis-delete` · Epic: `03-by-hand` · Ticket: `01-menu-item-reason`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/analysis-delete.
```

Ready when: the folder exists.

Every `pnpm` command below is run with this prefix: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui test 2>&1 \| grep -E 'Tests +[0-9]+ (passed\|failed)\|failed' \| tail -3` | A `Tests` line with `passed` and no `failed` |
| 2 | `pnpm --filter @helios/ui exec vitest run src/components/dropdown-menu 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed`, no `failed`, and the count is 1 or more |
| 3 | `grep -rl 'Deprecate it first.' packages/ui/src/components/dropdown-menu/ \| grep -c 'stories'` | `1` or more |
| 4 | `pnpm --filter @helios/ui check 2>&1 \| tail -3; echo "exit=$?"` | No error lines |
| 5 | `pnpm --filter @titration/web check 2>&1 \| grep -ci 'error'` | `0` |
| 6 | `git diff --name-only origin/main -- apps/web \| wc -l` (run only if this ticket is validated before ticket 02 is implemented; otherwise skip) | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
