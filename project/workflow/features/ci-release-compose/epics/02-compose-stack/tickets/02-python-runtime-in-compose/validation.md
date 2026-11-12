# Validation 02 · The Python runtime in Compose

Feature: `ci-release-compose` · Epic: `02-compose-stack` · Ticket: `02-python-runtime-in-compose`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Docker with Linux containers running. Work in `/home/andres/Helios/titration/.claude/worktrees/ci-release-compose/infra/compose`.

```sh
cp .env.example .env
sed -i -E 's/^(POSTGRES_PASSWORD|HFS_DB_PASSWORD|TITRATION_DB_PASSWORD|INGEST_DB_PASSWORD|ASSISTANT_DB_PASSWORD)=.*/\1=v-secret-1/' .env
grep -q '^WEB_PORT=' .env && sed -i -E 's/^WEB_PORT=.*/WEB_PORT=8089/' .env || echo 'WEB_PORT=8089' >> .env
GID=$(docker run --rm -v /var/run/docker.sock:/var/run/docker.sock alpine:3.22 stat -c %g /var/run/docker.sock); echo "gid=$GID"
grep -q '^DOCKER_GID=' .env && sed -i -E "s/^DOCKER_GID=.*/DOCKER_GID=$GID/" .env || echo "DOCKER_GID=$GID" >> .env
```

Ready when: `gid=` printed a number and `grep '^DOCKER_GID=' .env` shows it. If the password variable names differ from the five above, use the names `.env.example` documents and report it.

## Preconditions

- Port 8089 free; no Compose project `titration` running (`docker compose ls`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -v '^DOCKER_GID=' .env > /tmp/nogid.env && docker compose --env-file /tmp/nogid.env config -q; echo "exit $?"` | a message naming `DOCKER_GID`, then `exit 1` |
| 2 | `docker compose config -q; echo "exit $?"` | `exit 0` |
| 3 | `docker compose build` (allow up to 45 minutes) | exits 0 |
| 4 | `docker image ls --format '{{.Repository}}:{{.Tag}}' \| grep -E '^titration-(analysis\|transform)-runtime:1$' \| sort` | `titration-analysis-runtime:1` and `titration-transform-runtime:1` |
| 5 | `docker compose up -d --wait --wait-timeout 300; echo "exit $?"` | `exit 0` |
| 6 | `docker compose ps -a --format '{{.Service}} {{.Health}}'` | five lines (`postgres`, `hfs`, `titration`, `ingest`, `web`) all `healthy`; no line for `analysis-runtime` or `transform-runtime` |
| 7 | `docker compose exec -T titration docker run --rm titration-analysis-runtime:1 python3 --version` | a line starting with `Python 3.14.` |
| 8 | `docker compose exec -T titration id -u` | a number other than `0` |
| 9 | `curl -s http://localhost:8089/api/titration/health` | contains `"database":"ready"` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker compose down -v
rm -f .env /tmp/nogid.env
```
