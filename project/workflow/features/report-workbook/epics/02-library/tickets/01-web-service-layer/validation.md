# Validation 01 · Web service layer, reports store and routes

Feature: `report-workbook` · Epic: `02-library` · Ticket: `01-web-service-layer`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/report-workbook.
```

Ready when: the folder exists.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web exec vitest run src/services/reports 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed` |
| 2 | `pnpm --filter @titration/web exec vitest run src/stores/reports 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed` |
| 3 | `pnpm --filter @titration/web exec vitest run src/services/titration 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed` |
| 4 | `pnpm --filter @titration/web check 2>&1 \| grep -ci "error"` | `0` |
| 5 | `grep -c "reports.create\|reports.edit" apps/web/src/shell/permissions.ts` | `2` or more |
| 6 | `grep -c "/reports/new\|reports/:id/editor\|reports/:id/document\|:id/editor\|:id/document" apps/web/src/shell/router.tsx` | `3` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Reports cannot be deleted in this feature; the ones you created stay.

```sh
nothing
```
