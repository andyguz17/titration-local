# Epic 02 · HFS seed script

Feature: `release-data-seed` · Status: see `state.json`

## Goal

A person can point one script at any HFS and get it loaded with Titration's six view definitions plus the `sql-view` Library and with the TPAD synthetic dataset, and know for sure whether it worked: the script publishes the views Bundle, asks HFS to pull the dataset's Bulk Data manifest with `$bulk-submit`, waits for the final status, counts the Patients under the Organization's tenant and prints one line with the result, exit code 0; any failure prints one observed-versus-expected line and exit code 1. The same script runs as the Compose service `seed`, so the stack can be loaded with `docker compose run --rm seed`, and the views Bundle it publishes is checked in CI against what `fhir-load` generates.

## Why this is one testable unit

Everything is observable from outside: the script's exit code and its last line, the Patient count HFS answers under the tenant, the number of ViewDefinitions and Libraries HFS holds, and a test command that goes red when the committed views file is edited. No product screen is involved.

## Start

From the worktree folder (`/home/andres/Helios/titration/.claude/worktrees/release-data-seed`), with Docker Desktop running and internet access (HFS downloads the dataset from S3).

```sh
docker network create seed-net
docker run -d --name seed-hfs --network seed-net -p 5190:8080 -v seed-hfs-data:/data -e HFS_SERVER_HOST=0.0.0.0 -e HFS_STORAGE_BACKEND=sqlite -e HFS_DATABASE_URL=/data/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
```

Open: `http://localhost:5190/health`. Ready when: it answers 200.

## Scenarios

### S1 · The committed views file cannot drift

- Given: the worktree at the epic's last commit
- When: `pnpm --filter @titration/fhir-load test` runs, then a character inside a `"name"` value of `infra/compose/seed/views.json` is changed and the tests run again, then `pnpm --filter @titration/fhir-load views ../../infra/compose/seed/views.json` rewrites the file
- Then: the first run is green; the second run fails with a message that names `infra/compose/seed/views.json` and the `views` command; after the rewrite `git diff --stat infra/compose/seed/views.json` prints nothing

### S2 · The script loads a small manifest and tells the truth

- Given: the standalone HFS above, empty, and a manifest listing only the dataset's `Patient.ndjson` (3,045 resources) served on the same Docker network (see ticket 02's validation for the exact commands)
- When: `HFS_URL=http://localhost:5190 SEED_MANIFEST_URL=http://seed-manifest/manifest.json SEED_EXPECTED_PATIENTS=3045 sh infra/compose/seed/load.sh` runs
- Then: it exits 0, its last line starts with `seed: done` and contains `3045 patients`; `GET /Patient?_summary=count&_total=accurate` with `X-Tenant-ID: northgate-health` answers `"total":3045`; `GET /ViewDefinition?_summary=count` answers 6 and `GET /Library?_summary=count` answers 1 under the same tenant; running the script a second time exits 0 with the same count; running it with a manifest URL that answers 404 exits 1 and prints a line starting with `seed: FAILED`

### S3 · The Compose service loads the whole v3 dataset

- Given: a Compose stack from this worktree with only `postgres` and `hfs` started
- When: `docker compose -p release-data-seed -f infra/compose/compose.yaml --env-file <env> run --rm seed` runs with the defaults
- Then: it exits 0 and ends with `seed: done` and `3045 patients`; HFS inside the stack answers 3045 Patients under the tenant; the person notes how long it took (this number sets the deploy's timeout in epic 03)

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-views-bundle-file` | M | `01-fhir-load-leaves-the-deployment/01-compose-without-sample` | `infra/compose/seed/views.json`, the `views` command of `fhir-load` that writes it, and the test that fails when the file differs from `viewsBundle()` |
| `02-load-script` | M | `01-views-bundle-file` | `infra/compose/seed/load.sh`: health wait, views Bundle, `$bulk-submit`, completion, status polling with `Retry-After`, error check, Patient count, one result line |
| `03-compose-seed-service` | S | `02-load-script` | The `seed` service (profile `seed`, pinned curl image) with its variables in `.env.example`, the compose README section, and the `images.yml` check covering the profile |
