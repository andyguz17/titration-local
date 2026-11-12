# Validation 03 · Sample and Assistant profiles

Feature: `ci-release-compose` · Epic: `02-compose-stack` · Ticket: `03-sample-and-assistant-profiles`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Docker with Linux containers running. Work in `/home/andres/Helios/titration/.claude/worktrees/ci-release-compose/infra/compose`.

```sh
cp .env.example .env
sed -i -E 's/^(POSTGRES_PASSWORD|HFS_DB_PASSWORD|TITRATION_DB_PASSWORD|INGEST_DB_PASSWORD|ASSISTANT_DB_PASSWORD)=.*/\1=v-secret-1/' .env
for kv in WEB_PORT=8089 SEED_SAMPLES=true ASSISTANT_ENABLED=true; do k=${kv%%=*}; grep -q "^$k=" .env && sed -i -E "s/^$k=.*/$kv/" .env || echo "$kv" >> .env; done
GID=$(docker run --rm -v /var/run/docker.sock:/var/run/docker.sock alpine:3.22 stat -c %g /var/run/docker.sock)
grep -q '^DOCKER_GID=' .env && sed -i -E "s/^DOCKER_GID=.*/DOCKER_GID=$GID/" .env || echo "DOCKER_GID=$GID" >> .env
H='X-Organization-Id: northgate-health'; B=http://localhost:8089/api/titration
```

Ready when: `grep -E '^(SEED_SAMPLES|ASSISTANT_ENABLED|DOCKER_GID|WEB_PORT)=' .env` prints four lines. Keep `H` and `B` defined for the steps (re-define them in each shell call).

## Preconditions

- Port 8089 free; no Compose project `titration` running; no `ANTHROPIC_API_KEY` set in `.env` (leave it empty).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `docker compose --profile sample --profile assistant config --images \| grep -c ':latest'; echo done` | `0` then `done` |
| 2 | `docker compose --profile sample --profile assistant build` (allow up to 45 minutes) | exits 0 |
| 3 | `docker compose --profile sample --profile assistant up -d --wait --wait-timeout 420; echo "exit $?"` | `exit 0` |
| 4 | `docker compose --profile sample --profile assistant ps -a --format '{{.Service}} {{.State}} {{.Health}} {{.ExitCode}}'` | `postgres`, `hfs`, `titration`, `ingest`, `web`, `mcp`, `assistant` as `running healthy`; `fhir-load` as `exited` with exit code `0` |
| 5 | `curl -s -H "$H" $B/analyses/folders` | a JSON body with `"items"` and at least one folder `id` |
| 6 | `for f in $(curl -s -H "$H" $B/analyses/folders \| grep -o '"id":"[^"]*"' \| cut -d'"' -f4); do curl -s -H "$H" "$B/analyses?folder=$f" \| grep -o '"id":"[^"]*"' \| head -1; done \| head -1 \| cut -d'"' -f4 \| tee /tmp/aid` | prints one analysis id (non-empty) |
| 7 | `A=$(cat /tmp/aid); curl -s -X POST -H "$H" -H "Idempotency-Key: v-$(date +%s)" -H 'Content-Type: application/json' -d '{}' -w '\n%{http_code}\n' $B/analyses/$A/runs \| tee /tmp/run.out` | last line `200`, `201` or `202` (runs start asynchronously); the body contains `"id":"` |
| 8 | `A=$(cat /tmp/aid); R=$(grep -o '"id":"[^"]*"' /tmp/run.out \| head -1 \| cut -d'"' -f4); for i in $(seq 1 60); do body=$(curl -s -H "$H" $B/analyses/$A/runs/$R); echo "$body" \| grep -q '"status":"ok"' && break; echo "$body" \| grep -q '"status":"failed"' && break; sleep 3; done; echo "$body" \| grep -o '"status":"[a-z]*"' \| head -1; echo "$body" \| grep -o '"rowCount":[0-9]*' \| sort -t: -k2 -n -r \| head -1` | `"status":"ok"` and a `"rowCount":N` with N greater than 0 |
| 9 | `curl -s http://localhost:8089/api/assistant/health` | a JSON body containing `"model"`, `"tools"`, `"database"` and `"configured":false` |
| 10 | `docker compose --profile sample --profile assistant logs assistant 2>&1 \| grep -c 'sk-ant'; echo done` | `0` then `done` |
| 11 | `docker compose --profile sample --profile assistant down -v; sed -i -E 's/^SEED_SAMPLES=.*/SEED_SAMPLES=false/' .env; docker compose up -d --wait --wait-timeout 300; docker compose ps -a --format '{{.Service}}' \| sort \| tr '\n' ' '` | exactly `hfs ingest postgres titration web ` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker compose --profile sample --profile assistant down -v
rm -f .env /tmp/aid /tmp/run.out
```
