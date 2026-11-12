# Validation 01 · Analyses service layer and store

Feature: `analysis-workbook` · Epic: `02-library` · Ticket: `01-service-and-store`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-workbook`.

```sh
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
```

Ready when: both exit 0.

## Preconditions

- None beyond the build.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ls apps/web/src/services/analyses` | `index.ts` and `index.test.ts` exist |
| 2 | `ls apps/web/src/stores` | `analyses.ts` and `analyses.test.ts` exist |
| 3 | `grep -cE "^export (async )?(function|const) " apps/web/src/services/analyses/index.ts` | At least 15 |
| 4 | `grep -n "Idempotency-Key" apps/web/src/services/analyses/index.ts` | At least one line |
| 5 | `grep -n "from 'react'\|from \"react\"" apps/web/src/services/analyses/index.ts` | No line |
| 6 | `pnpm --filter @titration/web check` | Exit 0 |
| 7 | `pnpm --filter @titration/web test` | Exit 0; the output lists `services/analyses/index.test.ts`, `stores/analyses.test.ts` and `shell/boundary.test.ts` as passed |
| 8 | `grep -n "AnalysisSummary\|ClinicalDraft" apps/web/src/services/titration/index.ts` | Both names exported |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# nothing to stop
```
