# Validation 02 · The unused recharts entry leaves the library

Feature: `analysis-page-craft` · Epic: `08-sources-charts` · Ticket: `02-remove-recharts-entry`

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
| 1 | `grep -c recharts packages/ui/package.json pnpm-lock.yaml` | Both `0` |
| 2 | `git grep -l -i recharts -- ':!docs' ':!*.md' \| wc -l` | `0` |
| 3 | `pnpm --filter @helios/ui build >/dev/null 2>&1 && ls packages/ui/dist \| grep -c recharts` | `0` |
| 4 | `pnpm --filter @helios/ui test 2>&1 \| grep -E 'Tests +\|failed' \| tail -2 && pnpm --filter @titration/web check 2>&1 \| tail -2` | `Tests` line with `passed`, no `failed`; the check ends without error |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
