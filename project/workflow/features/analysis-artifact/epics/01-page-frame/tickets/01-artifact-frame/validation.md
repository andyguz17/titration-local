# Validation 01 · The frame a page runs in

Feature: `analysis-artifact` · Epic: `01-page-frame` · Ticket: `01-artifact-frame`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/analysis-artifact.

Every command starts with this literal prefix, written `ENV` below:

```
env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs
```

## Preconditions

- Playwright's browsers are present: `ENV pnpm --filter @titration/web exec playwright install chromium firefox` (a download; run it once).
- WebKit is exercised in CI only; this machine runs Chromium and Firefox.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ENV pnpm --filter @helios/ui build` | Exit code 0 |
| 2 | `ENV pnpm --filter @titration/web build` | Exit code 0 |
| 3 | `ls apps/web/dist/artifact-frame.html` | The file is listed |
| 4 | `ENV pnpm --filter @titration/web test:frame -- --project=chromium --project=firefox` | Exit code 0; the summary reports 0 failed and at least 22 passed (11 cases on each browser) |
| 5 | `ENV pnpm --filter @titration/web test:frame -- --project=chromium --list` | The list names cases for: a kit page shown, fetch, image from another site, navigation, popup, form, the parent's document, cookies and storage, a compile error with its line, an unknown import, a component that throws, a page that never finishes, and a message from elsewhere |
| 6 | `grep -c "frame-src" apps/web/Caddyfile` | Prints 1 or more |
| 7 | `grep -n "sandbox=" -r apps/web/src/artifact-frame --include=*.tsx` | Every match reads `sandbox="allow-scripts"` and nothing more inside the quotes |
| 8 | `grep -c "test:frame" .github/workflows/ci.yml` | Prints 1 or more |
| 9 | `ENV pnpm --filter @titration/web check` then `ENV pnpm --filter @titration/web test` | Both exit 0; the output of `test` names no browser project |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
