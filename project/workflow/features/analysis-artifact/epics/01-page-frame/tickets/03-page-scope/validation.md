# Validation 03 · The list of what a page may import

Feature: `analysis-artifact` · Epic: `01-page-frame` · Ticket: `03-page-scope`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/analysis-artifact.

Every command starts with this literal prefix, written `ENV` below:

```
env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs
```

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ENV pnpm --filter @helios/ui build` | Exit code 0 |
| 2 | `ENV node -e "const s=require('./packages/ui/schemas/page-scope.v1.json');console.log(s.schemaVersion, s.modules.map(m=>m.name).join(' '))"` | Prints `1 react @helios/ui/page` |
| 3 | `ENV node -e "const s=require('./packages/ui/schemas/page-scope.v1.json');import('./packages/ui/dist/page.js').then(m=>{const a=Object.keys(m).filter(k=>k!=='PageBridge').sort().join(' ');const b=s.modules[1].exports.map(e=>e.name).sort().join(' ');console.log(a===b)})"` | Prints `true` |
| 4 | `ENV node -e "const s=require('./packages/ui/schemas/page-scope.v1.json');const c=require('./packages/ui/schemas/chart-catalog.v1.json');console.log(JSON.stringify([...s.chartKinds].sort())===JSON.stringify(c.kinds.map(k=>k.kind??k.id??k).sort()))"` | Prints `true` |
| 5 | `ENV node -e "const s=require('./packages/ui/schemas/page-scope.v1.json');console.log(['while','async','await','for'].every(w=>JSON.stringify(s.forbidden).includes(w)))"` | Prints `true` |
| 6 | `ENV pnpm --filter @helios/ui check` | Exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
