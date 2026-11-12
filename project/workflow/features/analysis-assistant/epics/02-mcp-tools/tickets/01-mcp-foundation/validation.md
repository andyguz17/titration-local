# Validation 01 · MCP foundation

Feature: `analysis-assistant` · Epic: `02-mcp-tools` · Ticket: `01-mcp-foundation`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). Docker Desktop with Linux containers.

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/titration dev
Titration__BaseUrl=http://localhost:5162 Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/mcp dev
```

Last two in the background. Ready when: `curl -s http://localhost:5162/health` answers 200; `curl -s http://localhost:5160/health` answers 200 with `"titration":"configured"` and `"hfs":"configured"`.

## Preconditions

- Ports 5487, 5172, 5162 and 5160 free. `npx @modelcontextprotocol/inspector` available (npx downloads it).
- `I` means `npx -y @modelcontextprotocol/inspector --cli http://localhost:5160/mcp --transport http`.
- `HO` means `--header "X-Organization-Id: northgate-health"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/mcp check` then `pnpm --filter @titration/mcp test` | Both exit 0 |
| 2 | `$I --method tools/list` | The list contains `titration_list_folders` with `"readOnlyHint":true` and title `Titration: list folders`, and `hfs_list_view_definitions` with `"readOnlyHint":true`; no `ping` |
| 3 | `$I $HO --method tools/call --tool-name titration_list_folders` | The result text is JSON with a `line` and `data.folders`; the folder names equal those of `curl -s -H "X-Organization-Id: northgate-health" http://localhost:5162/analyses/folders` |
| 4 | `$I --method tools/call --tool-name titration_list_folders` (no header) | The result is an error whose text contains `X-Organization-Id` |
| 5 | Read the mcp terminal output since step 3 | Two lines for `titration_list_folders`: the first with `ok` true and `organization` `northgate-health`, the second with `ok` false and an empty `organization`; no line contains folder names |
| 6 | `$I $HO --method tools/call --tool-name hfs_list_view_definitions` | JSON with `data.viewDefinitions` as a list (may be empty) and a `line` |
| 7 | Stop the mcp server; start it with only `Titration__BaseUrl=http://localhost:5162 pnpm --filter @titration/mcp dev`; `curl -s http://localhost:5160/health` | 200 with `"hfs":"missing"` |
| 8 | `git -C /home/andres/Helios/titration/.claude/worktrees/analysis-assistant status --porcelain services/mcp` | No generated client file is listed as untracked (the generated folder is ignored) |
| 9 | `grep -c "readOnlyHint\|Inspector\|X-Organization-Id" services/mcp/README.md` | 3 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop both dev servers
docker rm -f titration-pg-validate titration-hfs-validate
```
