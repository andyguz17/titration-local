# Validation 01 · HFS 0.2.8 everywhere it is pinned

Feature: `hfs-upgrade-and-view-failures` · Epic: `01-hfs-upgrade` · Ticket: `01-bump-hfs-pin`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100, HFS http://localhost:5270. Run file commands in /home/andres/Helios/titration/.claude/worktrees/hfs-upgrade-and-view-failures.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5262/health` prints `200`.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c "image: ghcr.io/heliossoftware/hfs:0.2.8" infra/compose/compose.yaml` | `1` |
| 2 | `grep -c "heliossoftware/hfs:0.2.5" infra/compose/compose.yaml` | `0` |
| 3 | `grep -c '"Hfs:ImageTag"\] ?? "0.2.8"' apphost/apphost.cs` | `1` |
| 4 | `grep -c "hfs:0.2.8" services/titration/Titration.Tests/Hfs/HfsViewsIntegrationTests.cs` | `1` |
| 5 | `grep -c "0.2.5" apphost/README.md services/titration/README.md \| grep -vc ":0$"` | `0` |
| 6 | `grep -c "0.2.8" apphost/README.md` and `grep -c "0.2.8" services/titration/README.md` | Each prints `1` or more |
| 7 | `curl -s http://localhost:5270/health` | Contains `"service":"hfs"` and `"version":"0.2.8"` |
| 8 | `curl -s http://localhost:5262/health \| python3 -c "import json,sys; h=json.load(sys.stdin)['services']['hfs']; print(h['status'], h['version'])"` | `ready 0.2.8` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
