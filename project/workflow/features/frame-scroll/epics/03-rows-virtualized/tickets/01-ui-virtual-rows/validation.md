# Validation 01 · Table renders only the rows in view

Feature: `frame-scroll` · Epic: `03-rows-virtualized` · Ticket: `01-ui-virtual-rows`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/frame-scroll`. Every shell command here carries the literal `env PATH=… DOTNET_ROOT=… SSL_CERT_DIR=…` prefix; copy it exactly.

```sh
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm install --frozen-lockfile
```

Ready when: the install exits 0 (the lockfile already contains the new dependency).

## Preconditions

- Chrome installed (the fidelity script needs it).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c '"@tanstack/react-virtual"' packages/ui/package.json` | `1` |
| 2 | `git diff --name-only \| grep -c "package.json$"` | `1` (only `packages/ui/package.json`; no other workspace gained a dependency) |
| 3 | `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @helios/ui check` | Exit 0 |
| 4 | `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @helios/ui exec vitest run --reporter=verbose src/components/table 2>&1 \| grep -i "virtual\|10,000\|10000\|spacer\|first rows"` | At least three passing (`✓`) test names about virtual rows, including one with 10,000 rows and one about the first rows without a measured size; exit 0 |
| 5 | `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @helios/ui test` | Exit 0 |
| 6 | `grep -c "5,000\|5000" packages/ui/src/components/table/table.stories.tsx` | `1` or more |
| 7 | `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs FIDELITY_BROWSER=chromium pnpm --filter @helios/ui fidelity -- --all` | Exit 0, or failures limited to `home/Home-Dark` and `transforms/Main` |
| 8 | `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @helios/ui build` | Exit 0 |
| 9 | `git diff --name-only \| grep -c "^apps/web/"` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

None.
