# Validation 05 · assistant and mcp images

Feature: `ci-release-compose` · Epic: `01-service-images` · Ticket: `05-assistant-and-mcp-images`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/ci-release-compose`. Docker with Linux containers must be running.

```sh
docker version --format '{{.Server.Os}}'
```

Ready when: it prints `linux`.

## Preconditions

- Ports 13000 and 15160 on the host are free (`curl -s -o /dev/null -w '%{http_code}' http://localhost:13000/health` and the same for 15160 both print `000`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `docker build -f services/assistant/Dockerfile --build-arg VERSION=0.0.0-test --build-arg REVISION=abc1234 -t titration/assistant:test .` (allow up to 20 minutes) | exits 0 |
| 2 | `docker build -f services/mcp/Dockerfile --build-arg VERSION=0.0.0-test --build-arg REVISION=abc1234 -t titration/mcp:test .` (allow up to 20 minutes) | exits 0 |
| 3 | `git status --short \| grep -E "^\?\? [^/]+$\|openapi"; echo "exit $?"` | prints only `exit 1` |
| 4 | `docker run -d --rm --name v-assistant -p 13000:3000 titration/assistant:test` | prints a container id |
| 5 | `for i in $(seq 1 30); do code=$(curl -s -o /tmp/v-assistant.json -w '%{http_code}' http://localhost:13000/health); [ -s /tmp/v-assistant.json ] && break; sleep 2; done; echo "$code"; cat /tmp/v-assistant.json` | a three-digit status and a JSON body containing `"service"` and `"model"` (`"tools"` and `"database"` appear only when a tool source or a database is configured, so they are not required here) |
| 6 | `docker logs v-assistant 2>&1 \| grep -i -c "anthropic"; docker logs v-assistant 2>&1 \| grep -c "sk-ant"` | first number `1` or more (the missing-key warning), second number `0` |
| 7 | `docker run -d --rm --name v-mcp -p 15160:5160 titration/mcp:test` | prints a container id |
| 8 | `for i in $(seq 1 30); do code=$(curl -s -o /dev/null -w '%{http_code}' http://localhost:15160/health); [ "$code" = "200" ] && break; sleep 2; done; echo "$code"` | `200` |
| 9 | `for i in titration/assistant:test titration/mcp:test; do docker inspect --format '{{.Config.User}} {{index .Config.Labels "org.opencontainers.image.version"}} {{index .Config.Labels "org.opencontainers.image.revision"}}' $i; done` | two lines, each `<user> 0.0.0-test abc1234` with `<user>` non-empty, not `root`, not `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f v-assistant v-mcp
docker rmi titration/assistant:test titration/mcp:test
```
