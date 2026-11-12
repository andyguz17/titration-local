# Validation 01 · The MCP tools hand over a sample of each table

Feature: `analysis-row-windows` · Epic: `04-assistant-reads-structure` · Ticket: `01-mcp-table-sample`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/analysis-row-windows.
```

Ready when: `ls services/mcp/Titration.Mcp.csproj` prints the path.

## Preconditions

- Every command starts with this prefix, written here as `P`: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.
- The contract file exists: `ls services/titration/openapi/titration.json`; if it is missing, run `P pnpm --filter @titration/titration build` first.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `cd services/mcp && P dotnet build -warnaserror 2>&1 \| grep -E 'Build succeeded\|error' \| tail -3` | `Build succeeded`, no `error` line |
| 2 | `cd services/mcp/Titration.Mcp.Tests && P dotnet test --filter "FullyQualifiedName~Sample" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -3` | A `Passed!` line with at least 3 passed; no `Failed!`; no `No test matches` |
| 3 | `cd services/mcp/Titration.Mcp.Tests && P dotnet test 2>&1 \| grep -E 'Passed!\|Failed!' \| tail -3` | `Passed!`; no `Failed!` |
| 4 | `grep -c -i 'sample' services/mcp/Titration/RunTools.cs services/mcp/Titration/LibraryTools.cs` | Each file prints `1` or more |
| 5 | `grep -n -i 'first rows' services/mcp/Titration/RunTools.cs services/mcp/Titration/LibraryTools.cs \| wc -l` | `2` or more |
| 6 | `grep -c -i 'sample' services/mcp/README.md` | `1` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
