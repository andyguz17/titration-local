# Validation 02 · The page's run tools tell the Assistant when a table was cut

Feature: `analysis-row-windows` · Epic: `04-assistant-reads-structure` · Ticket: `02-client-tool-cut`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/analysis-row-windows.
```

Ready when: `ls apps/web/package.json` prints the path.

## Preconditions

- Every command starts with this prefix, written here as `P`: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet`.
- The contract file exists: `ls services/titration/openapi/titration.json`; if it is missing, run `P pnpm --filter @titration/titration build` first.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `P pnpm --filter @titration/web check 2>&1 \| tail -3` | No error line |
| 2 | `P pnpm --filter @titration/web exec vitest run src/pages/analyses/AnalysisClientTools.test.tsx 2>&1 \| grep -E 'Tests\|FAIL' \| tail -2` | Nothing failed; no `FAIL` line |
| 3 | `P pnpm --filter @titration/web exec vitest run src/pages/analyses/AnalysisClientTools.test.tsx -t "cut" 2>&1 \| grep -E 'Tests' \| tail -1` | At least `2 passed`; nothing failed |
| 4 | `grep -c 'more than' apps/web/src/pages/analyses/analysis-run-tools.ts apps/web/src/pages/analyses/blocks.ts \| grep -v ':0' \| wc -l` | `1` or more |
| 5 | `grep -c 'cut' apps/web/src/pages/analyses/analysis-run-tools.ts` | `3` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
