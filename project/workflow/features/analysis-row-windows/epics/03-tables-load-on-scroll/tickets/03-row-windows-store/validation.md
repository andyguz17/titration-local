# Validation 03 · The web asks for row windows, keeps them and tries a failed one again

Feature: `analysis-row-windows` · Epic: `03-tables-load-on-scroll` · Ticket: `03-row-windows-store`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/analysis-row-windows.
```

Ready when: `ls apps/web/package.json` prints the path.

## Preconditions

- Every command starts with this prefix, written here as `P`: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet`.
- The contract file exists (the web generates its types from it): `ls services/titration/openapi/titration.json`; if it is missing, run `P pnpm --filter @titration/titration build` first.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `P pnpm --filter @titration/web check 2>&1 \| tail -3; echo exit=$?` | Exit code 0 |
| 2 | `P pnpm --filter @titration/web exec vitest run src/stores -t "window" 2>&1 \| grep -E 'Tests\|FAIL' \| tail -3` | A `Tests` line with at least `6 passed`; nothing failed; no `FAIL` line |
| 3 | `P pnpm --filter @titration/web exec vitest run src/stores src/services 2>&1 \| grep -E 'Tests\|Test Files\|FAIL' \| tail -4` | Nothing failed; no `FAIL` line |
| 4 | `P pnpm --filter @titration/web exec vitest run src/shell/boundary.test.ts 2>&1 \| grep -E 'Tests\|FAIL' \| tail -2` | Passed; nothing failed |
| 5 | `grep -c 'getOutputRows' apps/web/src/services/analyses/index.ts` | `1` or more |
| 6 | `grep -rn 'getOutputRows' apps/web/src/pages \| wc -l` | `0` (pages do not call the service; no page uses the windows yet) |
| 7 | `grep -c -i 'row window' apps/web/README.md` | `1` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
