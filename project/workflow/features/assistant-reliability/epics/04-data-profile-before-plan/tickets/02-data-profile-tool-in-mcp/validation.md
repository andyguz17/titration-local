# Validation 02 · Data profile tool in the MCP

Feature: `assistant-reliability` · Epic: `04-data-profile-before-plan` · Ticket: `02-data-profile-tool-in-mcp`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/assistant-reliability`. Needs the .NET 10 SDK.

```sh
pnpm --filter @titration/mcp check
```

Ready when: the command exits 0.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c "titration_get_data_profile" services/mcp/README.md` | At least 1 |
| 2 | `grep -rn "titration_get_data_profile" services/mcp --include=*.cs -l \| grep -v Tests \| wc -l` | At least 1 |
| 3 | `dotnet test services/mcp/Titration.Mcp.Tests --filter "FullyQualifiedName~Profile" > /dev/null 2>&1; echo $?` (locale-independent: the exit code) | `0` |
| 4 | `pnpm --filter @titration/mcp test` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

None.
