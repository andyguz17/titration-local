# Validation 03 · ingest image

Feature: `ci-release-compose` · Epic: `01-service-images` · Ticket: `03-ingest-image`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/ci-release-compose`. Docker with Linux containers must be running.

```sh
docker version --format '{{.Server.Os}}'
```

Ready when: it prints `linux`.

## Preconditions

- Port 5163 on the host is free (`curl -s -o /dev/null -w '%{http_code}' http://localhost:5163/health` prints `000`). If not, use 15163 in steps 3 and 4 and report it.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `docker build -f services/ingest/Dockerfile --build-arg VERSION=0.0.0-test --build-arg REVISION=abc1234 -t titration/ingest:test .` (allow up to 15 minutes) | exits 0 |
| 2 | `git status --short \| grep -E "^\?\? [^/]+$"; echo "exit $?"` | prints only `exit 1` |
| 3 | `docker run -d --rm --name v-ingest -p 5163:5163 titration/ingest:test` | prints a container id |
| 4 | `for i in $(seq 1 30); do code=$(curl -s -o /tmp/v-ingest.json -w '%{http_code}' http://localhost:5163/health); [ -s /tmp/v-ingest.json ] && break; sleep 2; done; echo "$code"; cat /tmp/v-ingest.json` | a three-digit status and a body containing `"service":"ingest"` and `"database"` |
| 5 | `docker run --rm --entrypoint sh titration/ingest:test -c 'command -v docker \|\| echo none; command -v python3 \|\| echo none'` | two lines, both `none` |
| 6 | `docker inspect --format '{{.Config.User}}' titration/ingest:test` | non-empty, not `root`, not `0` |
| 7 | `docker inspect --format '{{index .Config.Labels "org.opencontainers.image.version"}} {{index .Config.Labels "org.opencontainers.image.revision"}}' titration/ingest:test` | `0.0.0-test abc1234` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f v-ingest
docker rmi titration/ingest:test
```
