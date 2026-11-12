# Validation 01 · HFS in Aspire

Feature: `analysis-runs` · Epic: `01-hfs-and-views` · Ticket: `01-hfs-in-aspire`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-runs`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5486:5432 -d postgres:17
pnpm install --frozen-lockfile
pnpm --filter @titration/titration build
```

Ready when: `docker ps` lists `titration-pg-validate`.

## Preconditions

- Docker Desktop is running (`docker ps` works). If not, report `step 0: Docker not available`.
- Ports 5486, 5171 and 5162 are free.
- `services/titration/README.md` has a section titled "HFS" with a `docker run` command. If it does not, report `step 0: README section HFS missing`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run the `docker run` command of the README section "HFS" exactly, with `--name titration-hfs-validate` and the host port set to 5171 | The container starts; `curl -s http://localhost:5171/health` answers 200 with `"service":"hfs"` within 30 seconds |
| 2 | Start the service: `ConnectionStrings__titration="Host=localhost;Port=5486;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5171 pnpm --filter @titration/titration dev`; then `curl -s http://localhost:5162/health` | 200 with `"status":"ok"` and `"hfs":"ready"` |
| 3 | `docker stop titration-hfs-validate`; poll `curl -s http://localhost:5162/health` every 5 seconds for up to 30 seconds | Reaches `"hfs":"unavailable"` with `"status":"ok"` |
| 4 | `docker start titration-hfs-validate`; poll health every 5 seconds for up to 30 seconds | Reaches `"hfs":"ready"` |
| 5 | Read the service console output | At least two lines mentioning `hfs`, one with `unavailable` and a later one with `ready`; no line contains a password |
| 6 | Stop the service (Ctrl+C). Start it again without `Hfs__BaseUrl` (keep the connection string); `curl -s http://localhost:5162/health` | 200 with `"status":"ok"` and `"hfs":"unavailable"` |
| 7 | `grep -n -E "hfs|5170|titration-hfs-data|/health|WaitFor|WithReference" apphost/apphost.cs` and `grep -n hfs apphost/README.md` (read the matching lines only) | `apphost.cs` declares a container resource named `hfs` with host port 5170, a volume `titration-hfs-data`, a health check on `/health`, and the `titration` project references it and waits for it; the README table has an `hfs` row naming port 5170 and Docker |
| 8 | Open `services/titration/README.md`, section "HFS" | Names `Hfs__BaseUrl`, the health `hfs` field, the 503 code `hfs_unavailable` and the standalone `docker run` command used in step 1 |
| 9 | `pnpm --filter @titration/titration check` and `dotnet test -nologo --filter "FullyQualifiedName!~Transforms"` run inside `services/titration` (the Transforms container tests need Linux cgroup v2 and failed on Windows before this feature; excluded here on the person's instruction) | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
