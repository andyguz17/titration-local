# Ticket 01 · Core stack

Feature: `ci-release-compose` · Epic: `02-compose-stack` · Size: L · Depends on: `01-service-images/02-titration-image`, `01-service-images/03-ingest-image`, `01-service-images/04-web-image`

## Read first

- `AGENTS.md` (rules 2, 3, 5, 7, 12, 13, 14)
- `.agents/skills/aspire-apphost/SKILL.md` (ports, health, the `services__<name>__http__0` convention) and `.agents/skills/repo-hygiene/SKILL.md`
- `docs/decisions/0023-ci-release-and-compose-stack.md`, `0011-postgresql-for-service-persistence.md` (one database per service), `0013-web-app-architecture.md`, `0019-analysis-runs-execution.md` (HFS is a private dependency, no authentication, tenant by `X-Tenant-ID`)
- `apphost/apphost.cs` and `apphost/PostgresHosting.cs` (the environment each service receives under Aspire: `ConnectionStrings__titration`, `ConnectionStrings__ingest`, `Hfs__BaseUrl`, `Documents__Path`, `ProductDatabase__SeedSamples`, `services__ingest__http__0`, `services__titration__http__0`, `INGESTION_VALIDATION_PRIVATE_DIR`; the HFS container's variables); `apphost/README.md`
- `services/titration/README.md` (HFS section: `HFS_DATABASE_URL`, the standalone `docker run` example), `services/ingest/README.md`
- HFS configuration: `gh api repos/HeliosSoftware/hfs/contents/README.md -q .content | base64 -d | sed -n '/## Using Docker Images/,/## Storage Backends/p;/HFS_STORAGE_BACKEND/p'` (`HFS_STORAGE_BACKEND=postgres`, `HFS_DATABASE_URL=postgresql://user:pass@host:5432/db`, `HFS_SERVER_HOST=0.0.0.0`, port 8080, the image runs as user `helios`)
- The five Dockerfiles of epic 01 (image names, ports, `curl` for healthchecks, build args)
- The Compose file of python-runtime for the robustness settings this repo's sibling uses: `gh api repos/HeliosSoftware/python-runtime/contents/compose.yaml -q .content | base64 -d` (healthchecks, `restart`, `logging`, `pull_policy`, `:?` required variables)

## Requirement

A new folder `infra/compose/` with `compose.yaml` (project name `titration`), `.env.example` and `postgres/init-databases.sh` (run by the official PostgreSQL image from `/docker-entrypoint-initdb.d/` on first start only). `docker compose build` builds the service images from the repository root with the `build:` sections (`context: ../..`, the Dockerfiles of epic 01, `VERSION` and `REVISION` build args from `.env` with defaults `dev` and `unknown`), and names them `titration/<service>:${TITRATION_VERSION:-dev}` so images loaded from a Release (same names) are used without building. Services:

- `postgres`: the official image pinned to an exact `17.x-alpine` tag; superuser password from `.env`; the init script creates the roles and databases `hfs`, `titration`, `ingest`, `assistant`, each role owning only its database, with passwords from `.env`; healthcheck `pg_isready`; volume `postgres-data`.
- `hfs`: `ghcr.io/heliossoftware/hfs:0.2.5` (the version `apphost/apphost.cs` pins; one place to bump is acceptable in two files only because the ADR says so), `HFS_SERVER_HOST=0.0.0.0`, `HFS_STORAGE_BACKEND=postgres`, `HFS_DATABASE_URL=postgresql://hfs:<password>@postgres:5432/hfs`; waits for postgres healthy; healthcheck passing only when `GET /health` answers 200, using what the image contains (it has no `curl`; the implementer states the probe used); no published port.
- `titration`: `titration/titration`, `ConnectionStrings__titration` for the `titration` role, `Hfs__BaseUrl=http://hfs:8080`, `services__ingest__http__0=http://ingest:5163`, `Documents__Path=/data/documents` on volume `titration-documents`, `ProductDatabase__SeedSamples=${SEED_SAMPLES:-false}`, `INGESTION_VALIDATION_PRIVATE_DIR=` (empty, as Aspire sets it); waits for postgres and hfs healthy; healthcheck `curl -f http://localhost:5162/health`; no published port.
- `ingest`: `titration/ingest`, `ConnectionStrings__ingest` for the `ingest` role, `services__titration__http__0=http://titration:5162`, `INGESTION_VALIDATION_PRIVATE_DIR=`; waits for postgres healthy; healthcheck on `/health`; no published port.
- `web`: `titration/web`, `TITRATION_URL=http://titration:5162`, `ASSISTANT_URL=http://assistant:3000`; the only published port, `${WEB_PORT:-80}:80`; waits for titration healthy; healthcheck on `/health`.

Every service: `restart: unless-stopped`, `logging` json-file with `max-size: 10m`, `max-file: "3"`, one internal network, `pull_policy: missing`. Every password and secret comes from `.env` through `${VAR:?set VAR in .env}` so an unfilled `.env.example` copy fails `docker compose config` with a message naming the variable. `.env.example` lists every variable with an English one-line comment and an empty value for secrets; it is committed, `.env` is already ignored by the root `.gitignore` (`.env*` except `.env.example`). No value is a secret; no file in the repository root is added or changed except none.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given `infra/compose/.env` copied from the example with the five passwords filled and `WEB_PORT=8089`, when `docker compose build` runs, then it exits 0 and `docker image ls` lists `titration/titration:dev`, `titration/ingest:dev`, `titration/web:dev`.
2. When `docker compose up -d --wait --wait-timeout 300` runs, then it exits 0 and `docker compose ps` shows `postgres`, `hfs`, `titration`, `ingest`, `web` as healthy.
3. `docker compose ps --format json` shows published ports only for `web`, and that port is `8089`.
4. `GET http://localhost:8089/` answers 200 `text/html`; `GET http://localhost:8089/api/titration/health` answers 200 with `"database":"ready"` and `"hfs":"ready"`; `GET http://localhost:8089/api/titration/analyses/folders` with header `X-Organization-Id: northgate-health` answers 200 with `"items"`.
5. `docker compose exec -T postgres psql -U titration -d titration -c 'select 1'` prints `1`; `docker compose exec -T postgres psql -U titration -d hfs -c 'select 1'` exits non-zero with `permission denied for database "hfs"`; the same pattern holds for `hfs` → `titration` and for `ingest` → `titration`.
6. `docker compose exec -T postgres psql -U hfs -d hfs -At -c "select count(*) from information_schema.tables where table_schema='public'"` prints a number greater than 0.
7. `docker compose exec -T titration curl -s -o /dev/null -w '%{http_code}' http://hfs:8080/health` prints `200`.
8. Given an unfilled copy of `.env.example`, when `docker compose config -q` runs, then it exits non-zero and the message names a `*_PASSWORD` variable.
9. `docker compose config --images` prints no image whose tag is `latest` and nothing without a tag.
10. `docker compose down -v` leaves no container, network or volume whose name starts with `titration_`.

## Constraints

- Nothing under `infra/compose/` runs a deploy, SSH or Terraform (ADR 0007 keeps `terraform apply` as the deploy of the demo). The init script is PostgreSQL's documented first-start mechanism, not a deploy script; it runs inside the container only.
- Vocabulary in comments and variable names: Organization, receiving, transform (rule 9).
- No literal password anywhere, including comments and the example file; no `latest`.
- The Aspire host is untouched; `pnpm dev` and `aspire run` keep working. Volume names must not collide with Aspire's (`titration-postgres-data`, `titration-hfs-data`): the Compose project name `titration` prefixes `postgres-data` and `titration-documents` into `titration_postgres-data` and `titration_titration-documents`.
- Follow the structure of the sibling Compose (python-runtime) for robustness settings; do not introduce a new tool (no Makefile, no Taskfile, no wrapper scripts).

## Out of scope

- The Docker socket, the runtime images and `DOCKER_GID` (ticket 02).
- The `sample` and `assistant` profiles (ticket 03); the README (ticket 04).
- HTTPS or a domain.

## Definition of done

- Acceptance statements 1 to 10 hold on Docker with Linux containers.
- `docker compose config -q` passes with a filled `.env`.
- No commented-out service, no TODO, every comment says why.
- Nothing committed; the report lists the files touched, the exact image tags pinned and the HFS healthcheck probe used.
