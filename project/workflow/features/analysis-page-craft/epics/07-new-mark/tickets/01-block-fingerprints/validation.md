# Validation 01 · Titration keeps a fingerprint of each block of every version

Feature: `analysis-page-craft` · Epic: `07-new-mark` · Ticket: `01-block-fingerprints`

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
| 1 | `pnpm --filter @titration/titration test 2>&1 \| tail -5` | Every test passed, none failed |
| 2 | `pnpm --filter @titration/mcp test 2>&1 \| tail -5` | Every test passed, none failed |
| 3 | `grep -c -E 'nothingAdded\|\badded\b' services/assistant/.agent/skills/product/analysis-page/SKILL.md` | `0` |
| 4 | `pnpm --filter @titration/assistant test 2>&1 \| tail -3` | Every test passed, none failed |
| 5 | `grep -c 'differs' services/titration/openapi/titration.json` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
