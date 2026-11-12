# Validation 01 · The view tools hand over the availability

Feature: `hfs-upgrade-and-view-failures` · Epic: `04-assistant-view-not-available` · Ticket: `01-mcp-view-tools`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/hfs-upgrade-and-view-failures.
```

Ready when: the folder exists.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c "A view with available false cannot be read right now: it has no row count, and no tool can read its rows." services/mcp/Titration/ViewTools.cs` | `1` |
| 2 | `grep -c "A view with a problem could not be profiled: its rows and column numbers are not facts." services/mcp/Titration/ViewTools.cs` | `1` |
| 3 | `(cd services/mcp && pnpm run check >/dev/null 2>&1; echo $?)` | `0` |
| 4 | `(cd services/mcp && pnpm run test 2>&1 \| tail -5)` | A summary line with `Failed: 0` (or no failed count) and a passed count of 1 or more; no line with `error` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
