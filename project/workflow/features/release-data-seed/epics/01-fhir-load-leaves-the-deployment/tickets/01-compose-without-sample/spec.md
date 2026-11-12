# Ticket 01 · Compose without the loader and the sample

Feature: `release-data-seed` · Epic: `01-fhir-load-leaves-the-deployment` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 2, 3, 5, 7, 13)
- `.agents/skills/repo-hygiene/SKILL.md`
- `.claude/workflow/features/release-data-seed/brief.md` (decisions 1, 4, 5)
- `infra/compose/compose.yaml` (services `web`, `fhir-load`, `titration`; the comment block above `fhir-load`)
- `infra/compose/.env.example`
- `packages/fhir-load/Dockerfile`, `packages/fhir-load/README.md`
- `docs/decisions/0024-synthea-fixtures-committed-modules.md` (decision 1: `fhir-load` is a development tool, never part of the deployment)

## Requirement

The Compose stack can no longer start the development loader or seed the product sample. The `fhir-load` service, its `sample` profile, the web's optional dependency on it and the `ProductDatabase__SeedSamples` environment line disappear from `infra/compose/compose.yaml`; `SEED_SAMPLES` and its comment disappear from `infra/compose/.env.example`. `packages/fhir-load/Dockerfile` is deleted because nothing builds it any more; the package keeps `generate`, `load`, `check` and `test` for Aspire and manual use. The titration service's own default (`SeedSamples: false` in `appsettings.json`) is what the stack now runs with, so a new product database is created without the sample analyses, sources or transforms.

## Acceptance

1. Given a copy of `.env.example` with every empty password filled, when `docker compose -f infra/compose/compose.yaml --env-file <copy> --profile assistant config --services` runs, then the output lists `postgres`, `hfs`, `hie`, `titration`, `ingest`, `web`, `mcp`, `assistant`, `analysis-runtime`, `transform-runtime` and nothing else.
2. Given the same, when `docker compose ... --profile assistant config --images` runs, then no image name contains `fhir-load`.
3. Given the same, when `docker compose ... config -q` runs with no profile, then it exits 0 (the web no longer depends on a service that does not exist).
4. `grep -n "fhir-load\|SeedSamples\|SEED_SAMPLES\|sample" infra/compose/compose.yaml infra/compose/.env.example` prints nothing.
5. `packages/fhir-load/Dockerfile` does not exist, and `packages/fhir-load/README.md` has no sentence about a Docker image or a Compose profile.
6. `pnpm --filter @titration/fhir-load check` and `pnpm --filter @titration/fhir-load test` stay green.

## Constraints

- Do not touch `services/titration`: `SeedSamples` keeps its default and its semantics; this ticket only stops passing a value from Compose.
- Keep the `volumes:` comment truthful: it already says `down -v` deletes databases, documents and HIE's data; it must not mention the sample.
- The comment on the `web` service's `depends_on` disappears with the dependency; do not leave a comment that describes a removed behaviour.
- English only; no file in the repo root; no new dependency.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The workflows (`images.yml`, `release.yml`, `build-image` action): ticket 02.
- READMEs other than `packages/fhir-load/README.md`, RELEASING.md, ADRs: ticket 03 and epic 03.
- Anything under `infra/compose/seed/`: epic 02.

## Definition of done

- Acceptance 1 to 6 hold; the report lists the exact `docker compose ... config --services` output.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code or describes something removed.
- Nothing committed; the report lists the files touched and the file deleted.
