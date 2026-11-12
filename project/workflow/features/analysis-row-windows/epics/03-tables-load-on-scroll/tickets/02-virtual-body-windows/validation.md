# Validation 02 · The virtualized table body takes a total and rows that have not arrived

Feature: `analysis-row-windows` · Epic: `03-tables-load-on-scroll` · Ticket: `02-virtual-body-windows`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/analysis-row-windows.
```

Ready when: the folder exists and `ls packages/ui/package.json` prints the path.

## Preconditions

- Every command starts with this prefix, written here as `P`: `env PATH=/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `P pnpm --filter @helios/ui check 2>&1 \| tail -3; echo exit=$?` | No error line; the command's own exit code is 0 |
| 2 | `P pnpm --filter @helios/ui exec vitest run src/components/table 2>&1 \| grep -E 'Tests\|Test Files\|FAIL' \| tail -4` | A `Tests` line with at least 5 more passed tests than failed, `0` failed, no `FAIL` line |
| 3 | `P pnpm --filter @helios/ui exec vitest run src/components/table -t "arrived" 2>&1 \| grep -E 'Tests' \| tail -1` | At least `2 passed`; nothing failed |
| 4 | `P pnpm --filter @helios/ui exec vitest run src/components/table -t "not loaded" 2>&1 \| grep -E 'Tests' \| tail -1` | At least `1 passed`; nothing failed |
| 5 | `grep -c -i 'arriv\|not loaded' packages/ui/src/components/table/table.stories.tsx` | `2` or more |
| 6 | `P pnpm --filter @helios/ui fidelity 2>&1 \| tail -3; echo exit=$?` | Exit code 0 |
| 7 | `P pnpm --filter @helios/ui build 2>&1 \| tail -2; echo exit=$?` | Exit code 0 |
| 8 | `P pnpm --filter @titration/web check 2>&1 \| tail -2; echo exit=$?` | Exit code 0 (the present callers still compile) |
| 9 | `git status --short -- apps/web \| wc -l` | `0` (this ticket changes nothing under `apps/web`) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
