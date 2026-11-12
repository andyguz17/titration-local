# Validation 04 · web image

Feature: `ci-release-compose` · Epic: `01-service-images` · Ticket: `04-web-image`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/ci-release-compose`. Docker with Linux containers must be running.

```sh
docker version --format '{{.Server.Os}}'
```

Ready when: it prints `linux`.

## Preconditions

- Port 8088 on the host is free (`curl -s -o /dev/null -w '%{http_code}' http://localhost:8088/` prints `000`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `docker build -f apps/web/Dockerfile --build-arg VERSION=0.0.0-test --build-arg REVISION=abc1234 -t titration/web:test .` (allow up to 20 minutes) | exits 0 |
| 2 | `git status --short \| grep -E "^\?\? [^/]+$\|openapi"; echo "exit $?"` | prints only `exit 1` |
| 3 | `docker run -d --rm --name v-web -p 8088:80 titration/web:test` | prints a container id |
| 4 | `for i in $(seq 1 15); do code=$(curl -s -o /dev/null -w '%{http_code}' http://localhost:8088/health); [ "$code" = "200" ] && break; sleep 1; done; echo "$code"` | `200` |
| 5 | `curl -s -i http://localhost:8088/ \| head -c 1500` | first line `HTTP/1.1 200`, a `Content-Type: text/html` header, and `<!doctype html>` or `<!DOCTYPE html>` in the body |
| 6 | `curl -s -o /dev/null -w '%{http_code} %{content_type}\n' http://localhost:8088/analyses` | starts with `200 text/html` |
| 7 | `curl -s -o /dev/null -w '%{http_code}\n' http://localhost:8088/api/titration/internal/anything; curl -s -o /dev/null -w '%{http_code}\n' http://localhost:8088/development/validation-profile/anything` | `404` and `404` |
| 8 | `curl -s -o /dev/null -w '%{http_code}\n' http://localhost:8088/api/titration/health` | `502` |
| 9 | `docker inspect --format '{{.Config.User}}' titration/web:test` | non-empty, not `root`, not `0` |
| 10 | `docker inspect --format '{{index .Config.Labels "org.opencontainers.image.version"}} {{index .Config.Labels "org.opencontainers.image.revision"}}' titration/web:test` | `0.0.0-test abc1234` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f v-web
docker rmi titration/web:test
```
