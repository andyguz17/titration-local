# Validation 03 · The Assistant fixes what is broken and never rewrites for looks

Feature: `analysis-page-craft` · Epic: `04-assistant-sight` · Ticket: `03-fix-only-broken-guidance`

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
| 1 | `pnpm --filter @titration/assistant test 2>&1 \| tail -5` | Every test passed, none failed |
| 2 | `for k in nothing-drawn invalid-geometry zero-size script-error overlapping-text cut-content; do grep -c "$k" services/assistant/.agent/skills/product/analysis-page/SKILL.md; done` | Six numbers, each 1 or more |
| 3 | `grep -c -i 'picture' services/assistant/.agent/skills/product/analysis-page/SKILL.md` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
