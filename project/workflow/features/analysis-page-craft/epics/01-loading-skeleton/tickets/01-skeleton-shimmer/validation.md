# Validation 01 · The loading skeleton moves as the artboard draws it

Feature: `analysis-page-craft` · Epic: `01-loading-skeleton` · Ticket: `01-skeleton-shimmer`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/analysis-page-craft, every command with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.
```

Ready when: `pnpm install --frozen-lockfile` exits 0.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui test 2>&1 \| grep -E 'Tests +\|failed' \| tail -3` | A `Tests` line with `passed` and no `failed` |
| 2 | `pnpm --filter @helios/ui check 2>&1 \| grep -ci ' error'` | `0` |
| 3 | `grep -c 'no shimmer or pulse' packages/ui/src/components/primitives/skeleton.tsx` | `0` |
| 4 | `grep -rn 'motion-reduce\|prefers-reduced-motion' packages/ui/src/components/primitives/skeleton.tsx packages/ui/src/styles 2>/dev/null \| wc -l` | 1 or more |
| 5 | `pnpm --filter @titration/web test:frame 2>&1 \| tail -5` | The run ends with every test passed and none failed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
