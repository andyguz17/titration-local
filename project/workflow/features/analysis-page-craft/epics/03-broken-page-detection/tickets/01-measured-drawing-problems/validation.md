# Validation 01 · The renderer measures what is broken in a page's own drawing

Feature: `analysis-page-craft` · Epic: `03-broken-page-detection` · Ticket: `01-measured-drawing-problems`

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
| 1 | `pnpm --filter @titration/web test:frame 2>&1 \| tail -8` | Every test passed, none failed |
| 2 | `pnpm --filter @titration/web test:frame 2>&1 \| grep -c -E 'invalid-geometry\|nothing-drawn\|zero-size\|script-error\|overlapping-text\|cut-content'` | 6 or more (each kind is named by a passing test) |
| 3 | `pnpm --filter @titration/web test:frame 2>&1 \| grep -i 'tests-pending-at-discharge'` | A passing test names the TPAD page |
| 4 | `pnpm --filter @titration/assistant test 2>&1 \| tail -5` | Every test passed, none failed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
