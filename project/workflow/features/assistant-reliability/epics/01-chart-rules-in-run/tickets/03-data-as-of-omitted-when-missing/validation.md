# Validation 03 · Data as of omitted when missing

Feature: `assistant-reliability` · Epic: `01-chart-rules-in-run` · Ticket: `03-data-as-of-omitted-when-missing`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/assistant-reliability`.

```sh
pnpm --filter @titration/web check
```

Ready when: the command exits 0.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web exec vitest run --reporter=verbose src/pages/analyses/analysis-format.test.ts src/pages/analyses/blocks.test.ts 2>&1 \| grep -i -c "data as of"` | At least 1 |
| 2 | `grep -rn "NaN" apps/web/src/pages/analyses/*.test.ts apps/web/src/pages/analyses/*.test.tsx \| grep -c "not\|never\|omit"` | At least 1 (a test asserts no NaN) |
| 3 | `pnpm --filter @titration/web test` (several minutes; give it a 600000 ms timeout) | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

None.
