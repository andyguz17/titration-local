# Epic 02 · Compose stack

Feature: `ci-release-compose` · Status: see `state.json`

## Goal

A person with a Linux host (or Docker Desktop) and a copy of the repository goes to `infra/compose/`, copies `.env.example` to `.env`, fills the passwords, runs `docker compose build` and `docker compose up -d`, and has the whole product running: PostgreSQL with four isolated databases, HFS on PostgreSQL, titration (able to run analyses through the host's Docker with the two runtime images Compose built), ingest, and the web on one published port. With the `sample` profile the stack has data and an analysis runs end to end; with the `assistant` profile the Assistant and its tool service join. Aspire stays the development path; this is the deployment artifact.

## Why this is one testable unit

The entry point is `docker compose up` in one folder and a browser on one port. The outputs are `docker compose ps` (every service healthy), the web page, `GET /api/titration/health` reporting its database and HFS as ready, and an analysis run that finishes `ok` with rows. The database isolation is observable with `psql` through `docker compose exec`. Nothing needs a code reader.

## Start

Docker with Linux containers. From the worktree root `/home/andres/Helios/titration/.claude/worktrees/ci-release-compose`:

```sh
cd infra/compose
cp .env.example .env            # then fill the four passwords and DOCKER_GID, see README.md
docker compose build            # the five service images plus the two runtime images; 20 to 40 minutes the first time
docker compose up -d --wait
docker compose ps
```

Open: `http://localhost` (or `http://localhost:<WEB_PORT>` when `.env` sets another port). Ready when: `docker compose ps` lists `postgres`, `hfs`, `titration`, `ingest`, `web` as `healthy` and the page shows Titration's Home.

## Scenarios

### S1 · The stack comes up healthy and only the web is published

- Given: `.env` filled, `docker compose up -d --wait` finished
- When: `docker compose ps`
- Then: the five services are `running (healthy)`; only `web` shows a published port; `curl http://localhost/api/titration/health` answers 200 with `"database":"ready"` and `"hfs":"ready"`

### S2 · Four databases, four roles, no cross access

- Given: the stack up
- When: `docker compose exec -T postgres psql -U titration -d titration -c 'select 1'` and then `docker compose exec -T postgres psql -U titration -d hfs -c 'select 1'`
- Then: the first prints `1`; the second fails with `permission denied for database "hfs"`

### S3 · HFS stores on PostgreSQL

- Given: the stack up
- When: `docker compose exec -T postgres psql -U hfs -d hfs -c '\dt'`
- Then: tables exist in the `hfs` database (HFS created its schema there), and `docker compose exec -T titration curl -s -o /dev/null -w '%{http_code}' http://hfs:8080/health` prints `200`

### S4 · The Python runtime is ready for analyses

- Given: the stack up and `DOCKER_GID` set in `.env`
- When: `docker compose exec -T titration docker run --rm titration-analysis-runtime:1 python3 --version`
- Then: `Python 3.14.x`; and `docker compose ps -a` shows no container for the runtime image services (they are build-only)

### S5 · Sample data and an analysis run end to end

- Given: `.env` with `SEED_SAMPLES=true`, then `docker compose --profile sample up -d --wait`
- When: in the browser, open `http://localhost/analyses`, open one of the sample analyses and start a run; or through the API: list the analyses with `X-Organization-Id: northgate-health`, `POST /api/titration/analyses/<id>/runs`, poll `GET .../runs/<runId>`
- Then: the run reaches `"status":"ok"` within three minutes and at least one block reports rows; the page shows the result

### S6 · Assistant profile

- Given: `.env` with `ASSISTANT_ENABLED=true` (and an `ANTHROPIC_API_KEY` if available), `docker compose --profile assistant build web && docker compose --profile assistant up -d --wait`
- When: `docker compose ps` and `curl http://localhost/api/assistant/health`
- Then: `assistant` and `mcp` are healthy and the health body names `model`, `tools` and `database`; without a key, `model.configured` is `false` and the stack still runs

### S7 · The file explains itself and refuses an unfilled `.env`

- Given: a fresh `cp .env.example .env` with the passwords empty
- When: `docker compose config -q`
- Then: it fails naming the first missing variable; `infra/compose/README.md` says how to fill it, how to install from a Release (`docker load`), how to upgrade and where the data lives

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-core-stack` | L | epic 01 tickets 02, 03, 04 | `compose.yaml`, `.env.example`, Postgres init with four databases, HFS on PostgreSQL, titration, ingest, web, healthchecks, order, volumes, logging |
| `02-python-runtime-in-compose` | M | 01 | Docker socket into titration, the two runtime images built by Compose and never started |
| `03-sample-and-assistant-profiles` | M | 02, epic 01 ticket 05 | `sample` (fhir-load image + seed) and `assistant` (assistant + mcp, web rebuilt with the switch) profiles |
| `04-compose-readme-and-config-check` | S | 03 | `infra/compose/README.md`, `infra/README.md` row, `docker compose config` behaviour |
