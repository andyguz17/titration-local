# Validation 01 · A page may carry its own styles and animations

Feature: `analysis-page-craft` · Epic: `05-free-pages` · Ticket: `01-frame-allows-page-styles`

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
| 1 | `pnpm --filter @titration/web test:frame 2>&1 \| tail -6` | Every test passed, none failed |
| 2 | `pnpm --filter @titration/web test:frame 2>&1 \| grep -c -i 'keyframes\|own style'` | 1 or more |
| 3 | `pnpm --filter @titration/web test 2>&1 \| grep -E 'Tests +\|failed' \| tail -3` | A `Tests` line with `passed` and no `failed` |
| 4 | `pnpm --filter @titration/web build >/dev/null 2>&1 && grep -o "style-src[^;]*" apps/web/dist/artifact-frame.html` | A `style-src` directive that allows inline styles; `grep -o "img-src[^;]*\|default-src[^;]*"` on the same file still shows `default-src 'none'` and no `img-src` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
