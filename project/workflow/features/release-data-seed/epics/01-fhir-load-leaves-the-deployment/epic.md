# Epic 01 · fhir-load leaves the deployment

Feature: `release-data-seed` · Status: see `state.json`

## Goal

The development loader `fhir-load` is no longer part of what a release ships or what the Compose stack can start: no `titration/fhir-load` image in CI or in the release assets, no `sample` profile, no `SEED_SAMPLES` switch anywhere in Compose or in the deploy. A fresh Compose stack therefore starts with an empty product database and an empty HFS, and every document that described the six deployables, the sixteen assets or the sample profile now describes five deployables, fourteen assets and no sample. `packages/fhir-load` stays as the Aspire development tool it always was.

## Why this is one testable unit

A person checks it without reading code: `docker compose config` lists the services and images of the stack, the workflow files name the images they build, and a search of the repository shows which documents still mention the removed pieces. Each check is a command with an exact expected output.

## Start

From the worktree folder (`/home/andres/Helios/titration/.claude/worktrees/release-data-seed`), nothing needs to run. Docker Desktop must be running for `docker compose config`.

```sh
cp infra/compose/.env.example /tmp/seed-check.env   # only to let `config` resolve required variables
```

Open: a terminal in the worktree. Ready when: `docker compose version` prints a version.

## Scenarios

### S1 · The Compose stack has no loader and no sample

- Given: the worktree at the epic's last commit
- When: `docker compose -f infra/compose/compose.yaml --env-file infra/compose/.env.example --profile assistant config --services` is run (after filling the empty passwords in a copy of `.env.example` with any letters)
- Then: the list has `postgres`, `hfs`, `hie`, `titration`, `ingest`, `web`, `mcp`, `assistant`, `analysis-runtime`, `transform-runtime` and no `fhir-load`; `grep -n "fhir-load\|sample\|SEED_SAMPLES" infra/compose/compose.yaml infra/compose/.env.example` prints nothing; `packages/fhir-load/Dockerfile` does not exist

### S2 · CI and the release build five service images

- Given: the same commit
- When: `grep -n "fhir-load" .github/workflows/*.yml .github/actions/build-image/action.yml` is run
- Then: nothing is printed; the `images` matrices of `images.yml` and `release.yml` list exactly `titration`, `ingest`, `web`, `assistant`, `mcp`; `release.yml` has no `SEED_SAMPLES`, no `--profile sample` and its `.env` block has no `SEED_SAMPLES` line

### S3 · The documents tell the truth

- Given: the same commit
- When: `grep -rn "six deployables\|sixteen\|six images\|profile sample\|--profile sample\|SEED_SAMPLES\|TITRATION_SEED_SAMPLES" RELEASING.md infra/README.md infra/compose/README.md .agents/skills/release/SKILL.md README.md CONTRIBUTING.md packages/README.md packages/fhir-load/README.md docs/decisions/0023-ci-release-and-compose-stack.md` is run
- Then: nothing is printed; `RELEASING.md` says five deployables and fourteen assets; `packages/fhir-load/README.md` says it runs under Aspire and by hand only; ADR 0025's mention of the sample is the only remaining one and it is addressed by epic 03

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-compose-without-sample` | S | none | Remove the `fhir-load` service, the `sample` profile, `SEED_SAMPLES` and the web's dependency on the loader from Compose; delete the loader's Dockerfile |
| `02-workflows-without-fhir-load` | S | `01-compose-without-sample` | Remove `fhir-load` from the `images.yml` and `release.yml` matrices, the sample profile and `SEED_SAMPLES` from the deploy, and the `--help` smoke branch from the build action |
| `03-docs-tell-the-truth` | S | `02-workflows-without-fhir-load` | Every runbook, README, skill and ADR 0023 describes five deployables, fourteen assets, no sample profile |
