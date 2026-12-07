# Validation 02 · The page kit

Feature: `analysis-artifact` · Epic: `01-page-frame` · Ticket: `02-page-kit`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/analysis-artifact.

Every command starts with this literal prefix, written `ENV` below:

```
env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs
```

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ENV pnpm --filter @helios/ui build` | Exit code 0 |
| 2 | `ENV node -e "import('./packages/ui/dist/page.js').then(m=>console.log(Object.keys(m).sort().join(' ')))"` | Prints exactly `AnalysisPage BarList Button Chart DataTable LineChart PageBridge PeriodPicker Select Sentence Stat StatRow useCalculation` |
| 3 | `ENV pnpm --filter @helios/ui check` then `ENV pnpm --filter @helios/ui test` | Both exit 0 |
| 4 | `ENV pnpm --filter @helios/ui build-storybook` then `grep -o '"page-[a-z-]*--[a-z-]*"' packages/ui/storybook-static/index.json \| sort -u` | The output includes `"page-stat--ready"`, `"page-stat--loading"`, `"page-stat--not-calculated"`, `"page-stat--failed"`, `"page-stat--new"`, and at least one id starting with each of `page-chart--`, `page-linechart--`, `page-barlist--`, `page-datatable--`, `page-select--`, `page-periodpicker--`, `page-analysispage--` |
| 5 | `grep -rn "#[0-9a-fA-F]\{6\}" packages/ui/src/page` | No output |
| 6 | `grep -c "@helios/ui/page" apps/web/vitest.config.ts` | Prints 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
