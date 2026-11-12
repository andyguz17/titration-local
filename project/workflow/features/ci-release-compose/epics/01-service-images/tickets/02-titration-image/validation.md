# Validation 02 · titration image

Feature: `ci-release-compose` · Epic: `01-service-images` · Ticket: `02-titration-image`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/ci-release-compose`. Docker with Linux containers must be running.

```sh
docker version --format '{{.Server.Os}}'
```

Ready when: it prints `linux`.

## Preconditions

- Port 5162 on the host is free (`curl -s -o /dev/null -w '%{http_code}' http://localhost:5162/health` prints `000`). If it prints `200`, a local titration is running: use port 15162 in steps 3 and 4 instead and report that you did.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `docker build -f services/titration/Dockerfile --build-arg VERSION=0.0.0-test --build-arg REVISION=abc1234 -t titration/titration:test .` (allow up to 15 minutes) | exits 0 |
| 2 | `git status --short \| grep -E "^\?\? [^/]+$"; echo "exit $?"` | prints only `exit 1` |
| 3 | `docker run -d --rm --name v-titration -p 5162:5162 titration/titration:test` | prints a container id |
| 4 | `for i in $(seq 1 30); do code=$(curl -s -o /tmp/v-titration.json -w '%{http_code}' http://localhost:5162/health); [ "$code" = "200" ] && break; sleep 2; done; echo "$code"; cat /tmp/v-titration.json` | `200`, and the body contains `"service":"titration"` and `"database":"unavailable"` |
| 5 | `docker run --rm --entrypoint docker titration/titration:test --version` | a line starting with `Docker version` |
| 6 | `docker inspect --format '{{.Config.User}}' titration/titration:test` | a non-empty value that is not `root` and not `0` (a numeric id such as `1654` or `64198` is fine) |
| 7 | `docker inspect --format '{{index .Config.Labels "org.opencontainers.image.version"}} {{index .Config.Labels "org.opencontainers.image.revision"}}' titration/titration:test` | `0.0.0-test abc1234` |
| 8 | `docker logs v-titration 2>&1 \| grep -i -c "sk-ant\|password="; echo done` | `0` then `done` (no secret-looking text in the log) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f v-titration
docker rmi titration/titration:test
```
