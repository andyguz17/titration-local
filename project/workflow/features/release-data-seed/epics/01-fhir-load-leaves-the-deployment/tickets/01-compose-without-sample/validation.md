# Validation 01 · Compose without the loader and the sample

Feature: `release-data-seed` · Epic: `01-fhir-load-leaves-the-deployment` · Ticket: `01-compose-without-sample`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree `/home/andres/Helios/titration/.claude/worktrees/release-data-seed`. Docker Desktop must be running.

```sh
sed 's/^\([A-Z_]*PASSWORD\)=$/\1=validationpass123/; s/^DOCKER_GID=$/DOCKER_GID=0/' infra/compose/.env.example > /tmp/release-data-seed.env
```

Ready when: `docker compose version` prints a version and `/tmp/release-data-seed.env` exists.

## Preconditions

- None beyond the setup.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `docker compose -f infra/compose/compose.yaml --env-file /tmp/release-data-seed.env --profile assistant config --services \| sort` | Exactly these ten lines, sorted: `analysis-runtime`, `assistant`, `hfs`, `hie`, `ingest`, `mcp`, `postgres`, `titration`, `transform-runtime`, `web` |
| 2 | `docker compose -f infra/compose/compose.yaml --env-file /tmp/release-data-seed.env --profile assistant config --images \| grep -c fhir-load` | Prints `0` |
| 3 | `docker compose -f infra/compose/compose.yaml --env-file /tmp/release-data-seed.env config -q; echo $?` | Prints `0` |
| 4 | `grep -n "fhir-load\|SeedSamples\|SEED_SAMPLES\|sample" infra/compose/compose.yaml infra/compose/.env.example; echo "rc=$?"` | No matching lines; prints `rc=1` |
| 5 | `ls packages/fhir-load/Dockerfile 2>&1` | An error saying the file does not exist |
| 6 | `grep -n -i "docker\|compose\|profile" packages/fhir-load/README.md; echo "rc=$?"` | No matching lines; prints `rc=1` |
| 7 | `pnpm --filter @titration/fhir-load check && pnpm --filter @titration/fhir-load test` | Both finish with exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
rm -f /tmp/release-data-seed.env
```
