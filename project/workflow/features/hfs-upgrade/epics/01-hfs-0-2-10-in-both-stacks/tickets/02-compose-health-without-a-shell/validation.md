# Validation 02 · Compose: HFS 0.2.10 and a health check without a shell

Feature: `hfs-upgrade` · Epic: `01-hfs-0-2-10-in-both-stacks` · Ticket: `02-compose-health-without-a-shell`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The Compose stack of this feature is up (the orchestrator starts it from /home/andres/Helios/titration/.claude/worktrees/hfs-upgrade/infra/compose with `docker compose -p titration-hfs-upgrade up -d --wait`, WEB_PORT=5480). Web http://localhost:5480.
```

Commands run in /home/andres/Helios/titration/.claude/worktrees/hfs-upgrade/infra/compose.

Ready when: `GET http://localhost:5480/api/titration/health` answers 200.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `docker compose -p titration-hfs-upgrade ps --format '{{.Service}} {{.Health}}'` | Every line that names a health ends in `healthy`; no line says `unhealthy` or `starting` |
| 2 | `docker compose -p titration-hfs-upgrade images hfs` | The tag column says `0.2.10` |
| 3 | `curl -s http://localhost:5480/api/titration/health` | 200; the body has `"hfs":{"status":"ready","version":"0.2.10"}` |
| 4 | `docker compose -p titration-hfs-upgrade --profile seed --profile assistant config --images \| grep -v '^titration/' \| sort -u` | Exactly these five lines: `curlimages/curl:8.17.0`, `ghcr.io/heliossoftware/cds-hooks-server:0.2.0`, `ghcr.io/heliossoftware/hfs:0.2.10`, `ghcr.io/heliossoftware/hie:0.3.0`, `postgres:17.11-alpine` |
| 5 | `grep -n -i -E "bash|/dev/tcp" compose.yaml README.md` | No output line mentions `hfs` (lines about the `hie` or `cds` checks are fine) |
| 6 | `docker compose -p titration-hfs-upgrade config -q; echo $?` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
