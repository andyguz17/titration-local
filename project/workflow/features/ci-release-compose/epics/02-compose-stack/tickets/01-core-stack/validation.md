# Validation 01 · Core stack

Feature: `ci-release-compose` · Epic: `02-compose-stack` · Ticket: `01-core-stack`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Docker with Linux containers running. Work in `/home/andres/Helios/titration/.claude/worktrees/ci-release-compose/infra/compose`.

```sh
docker version --format '{{.Server.Os}}'
cp .env.example .env
sed -i -E 's/^(POSTGRES_PASSWORD|HFS_DB_PASSWORD|TITRATION_DB_PASSWORD|INGEST_DB_PASSWORD|ASSISTANT_DB_PASSWORD)=.*/\1=v-secret-1/' .env
grep -q '^WEB_PORT=' .env && sed -i -E 's/^WEB_PORT=.*/WEB_PORT=8089/' .env || echo 'WEB_PORT=8089' >> .env
```

Ready when: `docker version` printed `linux` and `grep -c 'v-secret-1' .env` prints `5`. If the variable names in `.env.example` differ from the five above, use the names the file documents for the five passwords and report the difference.

## Preconditions

- Port 8089 is free on the host (`curl -s -o /dev/null -w '%{http_code}' http://localhost:8089/` prints `000`).
- No Compose project named `titration` is running (`docker compose ls` does not list `titration`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `cp .env.example /tmp/unfilled.env && docker compose --env-file /tmp/unfilled.env config -q; echo "exit $?"` | a message naming a variable ending in `_PASSWORD`, then `exit 1` |
| 2 | `docker compose config -q; echo "exit $?"` | `exit 0` |
| 3 | `docker compose config --images` | a list of images, each with a tag, none ending in `:latest` |
| 4 | `docker compose build` (allow up to 45 minutes) | exits 0 |
| 5 | `docker image ls --format '{{.Repository}}:{{.Tag}}' \| grep -E '^titration/(titration\|ingest\|web):dev$' \| sort` | three lines: `titration/ingest:dev`, `titration/titration:dev`, `titration/web:dev` |
| 6 | `docker compose up -d --wait --wait-timeout 300; echo "exit $?"` | `exit 0` |
| 7 | `docker compose ps --format '{{.Service}} {{.Health}} {{.Publishers}}'` | five lines (`postgres`, `hfs`, `titration`, `ingest`, `web`), each `healthy`; only the `web` line shows a published port and it contains `8089` |
| 8 | `curl -s -o /dev/null -w '%{http_code} %{content_type}\n' http://localhost:8089/` | starts with `200 text/html` |
| 9 | `curl -s http://localhost:8089/api/titration/health` | a body containing `"service":"titration"`, `"database":"ready"` and `"hfs":"ready"` |
| 10 | `curl -s -o /dev/null -w '%{http_code}\n' -H 'X-Organization-Id: northgate-health' http://localhost:8089/api/titration/analyses/folders` | `200` |
| 11 | `docker compose exec -T postgres psql -U titration -d titration -At -c 'select 1'` | `1` |
| 12 | `docker compose exec -T postgres psql -U titration -d hfs -c 'select 1' 2>&1; echo "exit $?"` | a line containing `permission denied for database "hfs"` and a non-zero exit |
| 13 | `docker compose exec -T postgres psql -U hfs -d titration -c 'select 1' 2>&1 \| grep -c 'permission denied'; docker compose exec -T postgres psql -U ingest -d titration -c 'select 1' 2>&1 \| grep -c 'permission denied'` | `1` and `1` |
| 14 | `docker compose exec -T postgres psql -U hfs -d hfs -At -c "select count(*) from information_schema.tables where table_schema='public'"` | a number greater than `0` |
| 15 | `docker compose exec -T titration curl -s -o /dev/null -w '%{http_code}' http://hfs:8080/health` | `200` |
| 16 | `docker compose down -v; docker volume ls --format '{{.Name}}' \| grep -c '^titration_'; docker compose ps -aq \| grep -c .` | `0` and `0` (only this Compose project's volumes and containers count; unrelated `titration-*` containers left by other test runs are ignored) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker compose down -v
rm -f .env /tmp/unfilled.env
```
