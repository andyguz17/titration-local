# Validation 04 · The parts the product draws around a page

Feature: `analysis-artifact` · Epic: `01-page-frame` · Ticket: `04-product-parts`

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
| 2 | `ENV node -e "import('./packages/ui/dist/index.js').then(m=>console.log(['ArtifactHeader','ArtifactStatus','ArtifactDataLine','ArtifactRow','ArtifactFallback','FileTabs','NewTag'].every(k=>k in m)))"` | Prints `true` |
| 3 | `ENV pnpm --filter @helios/ui build-storybook` then `grep -o '"patterns-artifact[a-z]*--[a-z-]*"\\|"patterns-filetabs--[a-z-]*"' packages/ui/storybook-static/index.json \| sort -u` | The output includes `"patterns-artifactheader--draft"`, `"patterns-artifactheader--being-made"`, `"patterns-artifactheader--not-finished"`, `"patterns-artifactrow--open"`, `"patterns-artifactrow--closed"`, one id starting with `"patterns-artifactfallback--`, and one starting with `"patterns-filetabs--` |
| 4 | `ENV pnpm --filter @helios/ui check` then `ENV pnpm --filter @helios/ui test` | Both exit 0 |
| 5 | `grep -rniE "\bedit\b\|about" packages/ui/src/components --include=file-tabs*.tsx` | No output |
| 6 | `grep -rn "#[0-9a-fA-F]\{6\}" packages/ui/src/components --include=artifact*.tsx --include=file-tabs*.tsx --include=new-tag*.tsx` | No output |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
