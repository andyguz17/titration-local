# Validation 02 · The load script

Feature: `release-data-seed` · Epic: `02-hfs-seed-script` · Ticket: `02-load-script`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in Git Bash from the worktree `/home/andres/Helios/titration/.claude/worktrees/release-data-seed`. Docker Desktop running; internet access (HFS downloads from S3). Port 5190 free.

```sh
docker network create seed-net
MSYS_NO_PATHCONV=1 docker run -d --name seed-hfs --network seed-net -p 5190:8080 -v seed-hfs-data:/data -e HFS_SERVER_HOST=0.0.0.0 -e HFS_STORAGE_BACKEND=sqlite -e HFS_DATABASE_URL=/data/fhir.db -e HFS_BULK_SUBMIT_OUTPUT_DIR=/data/submit ghcr.io/heliossoftware/hfs:0.2.5
mkdir -p ./tmp-seed-manifest
printf '%s\n' '{"transactionTime":"2026-10-23T20:54:45.560Z","request":"https://hfs-tpad-synthetic-data.s3.amazonaws.com/public/tpad/2026-10-22-v3/ndjson/$export","requiresAccessToken":false,"output":[{"type":"Patient","url":"https://hfs-tpad-synthetic-data.s3.amazonaws.com/public/tpad/2026-10-22-v3/ndjson/Patient.ndjson","count":3045}],"error":[]}' > ./tmp-seed-manifest/manifest.json
docker run -d --name seed-manifest --network seed-net nginx:stable-alpine
docker cp ./tmp-seed-manifest/manifest.json seed-manifest:/usr/share/nginx/html/manifest.json
```

Ready when: `curl -s -o /dev/null -w "%{http_code}" http://localhost:5190/health` prints `200` (retry every 5 seconds, up to 2 minutes) and `docker run --rm --network seed-net curlimages/curl:8.17.0 -s -o /dev/null -w "%{http_code}" http://seed-manifest/manifest.json` prints `200`. If the curl image tag does not exist, use `curlimages/curl:latest` for this readiness check only.

## Preconditions

- HFS at `http://localhost:5190` is empty: `curl -s -H "X-Tenant-ID: northgate-health" "http://localhost:5190/Patient?_summary=count&_total=accurate"` contains `"total":0`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `sh -n infra/compose/seed/load.sh; echo "rc=$?"` | Prints `rc=0` |
| 2 | `grep -n -e '\[\[' -e '^local \|  local ' -e 'jq' -e 'bin/bash' infra/compose/seed/load.sh; echo "rc=$?"` | No matching lines; prints `rc=1` |
| 3 | `time (HFS_URL=http://localhost:5190 SEED_MANIFEST_URL=http://seed-manifest/manifest.json SEED_EXPECTED_PATIENTS=3045 SEED_TIMEOUT_MINUTES=30 sh infra/compose/seed/load.sh; echo "rc=$?")` | Last two lines: a line starting with `seed: done` containing `3045 patients`, then `rc=0`; every other line starts with `seed:` |
| 4 | `curl -s -H "X-Tenant-ID: northgate-health" "http://localhost:5190/Patient?_summary=count&_total=accurate"` | Contains `"total":3045` |
| 5 | `curl -s -H "X-Tenant-ID: northgate-health" "http://localhost:5190/ViewDefinition?_summary=count&_total=accurate"` | Contains `"total":6` |
| 6 | `curl -s -H "X-Tenant-ID: northgate-health" "http://localhost:5190/Library?_summary=count&_total=accurate"` | Contains `"total":1` |
| 7 | `HFS_URL=http://localhost:5190 SEED_MANIFEST_URL=http://seed-manifest/manifest.json SEED_EXPECTED_PATIENTS=3045 SEED_TIMEOUT_MINUTES=30 sh infra/compose/seed/load.sh; echo "rc=$?"` | Last two lines: `seed: done ... 3045 patients ...`, then `rc=0` |
| 8 | `curl -s -H "X-Tenant-ID: northgate-health" "http://localhost:5190/Patient?_summary=count&_total=accurate"` | Still contains `"total":3045` |
| 9 | `HFS_URL=http://localhost:5190 SEED_MANIFEST_URL=http://seed-manifest/missing.json SEED_EXPECTED_PATIENTS=3045 SEED_TIMEOUT_MINUTES=10 sh infra/compose/seed/load.sh; echo "rc=$?"` | Last two lines: a line starting with `seed: FAILED` that contains `observed` and `expected`, then `rc=1`; finished in under 10 minutes |
| 10 | `HFS_URL=http://localhost:5190 SEED_MANIFEST_URL=http://seed-manifest/manifest.json SEED_EXPECTED_PATIENTS=1 SEED_TIMEOUT_MINUTES=1 sh infra/compose/seed/load.sh; echo "rc=$?"` | Last two lines: `seed: FAILED ...` containing `observed 3045` and `expected 1`, then `rc=1` |
| 11 | `HFS_URL=http://localhost:5199 SEED_TIMEOUT_MINUTES=1 sh infra/compose/seed/load.sh; echo "rc=$?"` | Last two lines: `seed: FAILED` naming health (the word `health`), then `rc=1`; finished in about one minute |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f seed-hfs seed-manifest; docker volume rm seed-hfs-data; docker network rm seed-net; rm -rf ./tmp-seed-manifest
```
