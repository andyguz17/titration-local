# Validation 03 · The Compose seed service

Feature: `release-data-seed` · Epic: `02-hfs-seed-script` · Ticket: `03-compose-seed-service`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in Git Bash from the worktree `/home/andres/Helios/titration/.claude/worktrees/release-data-seed`. Docker Desktop running; internet access; no other Compose project named `release-data-seed`.

```sh
sed 's/^\([A-Z_]*PASSWORD\)=$/\1=validationpass123/; s/^DOCKER_GID=$/DOCKER_GID=0/' infra/compose/.env.example > /tmp/release-data-seed.env
docker compose -p release-data-seed -f infra/compose/compose.yaml --env-file /tmp/release-data-seed.env up -d --wait postgres hfs
```

Ready when: the `up` command exits 0 and `docker compose -p release-data-seed -f infra/compose/compose.yaml --env-file /tmp/release-data-seed.env ps --status running --services | sort` prints `hfs` and `postgres`.

## Preconditions

- None beyond the setup (the volumes are new, so HFS is empty).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `docker compose -p release-data-seed -f infra/compose/compose.yaml --env-file /tmp/release-data-seed.env config --services \| grep -c '^seed$'` | Prints `0` |
| 2 | `docker compose -p release-data-seed -f infra/compose/compose.yaml --env-file /tmp/release-data-seed.env --profile seed config --services \| grep -c '^seed$'` | Prints `1` |
| 3 | `docker compose -p release-data-seed -f infra/compose/compose.yaml --env-file /tmp/release-data-seed.env --profile seed --profile assistant config --images` | One line is `curlimages/curl:<x.y.z>` with a numeric tag; no line ends in `:latest` |
| 4 | `grep -n "SEED_MANIFEST_URL=\|SEED_FILES_URL=\|SEED_EXPECTED_PATIENTS=\|SEED_TIMEOUT_MINUTES=" infra/compose/.env.example \| wc -l` | Prints `4` |
| 5 | `grep -n "2026-10-22-v3" infra/compose/.env.example \| wc -l` | At least `2` |
| 6 | `date; time (docker compose -p release-data-seed -f infra/compose/compose.yaml --env-file /tmp/release-data-seed.env run --rm seed; echo "rc=$?"); date` | Last lines before the times: a line starting with `seed: done` containing `3045 patients`, then `rc=0`. Record the elapsed minutes in the report. Wait as long as it takes; do not stop it |
| 7 | `docker compose -p release-data-seed -f infra/compose/compose.yaml --env-file /tmp/release-data-seed.env run --rm --entrypoint sh seed -c 'curl -s -H "X-Tenant-ID: northgate-health" "http://hfs:8080/Patient?_summary=count&_total=accurate"'` | Contains `"total":3045` |
| 8 | `docker compose -p release-data-seed -f infra/compose/compose.yaml --env-file /tmp/release-data-seed.env run --rm --entrypoint sh seed -c 'curl -s -H "X-Tenant-ID: northgate-health" "http://hfs:8080/ViewDefinition?_summary=count&_total=accurate"'` | Contains `"total":6` |
| 9 | `grep -n -i "run --rm seed" infra/compose/README.md \| wc -l` and `grep -n "seed: done" infra/compose/README.md \| wc -l` | Both at least `1` |
| 10 | `grep -n "profile seed" .github/workflows/images.yml` | One line, part of the `config --images` command |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker compose -p release-data-seed -f infra/compose/compose.yaml --env-file /tmp/release-data-seed.env --profile seed --profile assistant down -v --remove-orphans
rm -f /tmp/release-data-seed.env
```
