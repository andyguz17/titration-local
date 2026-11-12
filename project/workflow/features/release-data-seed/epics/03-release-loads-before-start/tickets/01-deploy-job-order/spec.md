# Ticket 01 · The deploy job seeds before the app starts

Feature: `release-data-seed` · Epic: `03-release-loads-before-start` · Size: M · Depends on: `02-hfs-seed-script/03-compose-seed-service`, `01-fhir-load-leaves-the-deployment/02-workflows-without-fhir-load`

## Read first

- `AGENTS.md` (rules 2, 3, 12, 13, 16)
- `.agents/skills/release/SKILL.md`
- `.claude/workflow/features/release-data-seed/brief.md` (decisions 2, 3, 6, 8, 9)
- `.github/workflows/release.yml`, job `deploy` (the whole `Deploy the Compose stack` step: `.env` block, `FRESH_DEPLOY`, the `down -v` guard, `PROFILES`, the `up`/health block, the image cleanup)
- `docs/decisions/0025-release-deploys-to-titration-heliossoftware.md` (decision points 2 and 5, and the 2026-10-30 amendment)
- `infra/compose/compose.yaml` (`seed` service, ticket 02/03) and `infra/compose/seed/load.sh` (what it prints, its exit codes, `SEED_TIMEOUT_MINUTES`)
- `infra/README.md` (the variables table, "Rules": one deploy path, no scripts on the host)

## Requirement

The `deploy` job of `release.yml` starts the stack in two halves with the seed between them. After the images are loaded, the bundle extracted and `.env` written, and after the existing `down -v` guarded by `FRESH_DEPLOY`:

1. `docker compose up -d --wait postgres hfs` (no profile).
2. When `FRESH_DEPLOY` is `true`: `docker compose run --rm seed`, its output streamed into the job log (the `seed:` lines). When it exits non-zero, the step prints `docker compose ps` and `docker compose logs --tail 40 hfs`, and exits 1: nothing else starts, the host has no web answering, and the job is red. When `FRESH_DEPLOY` is `false`, the seed is skipped and a log line says so (the data was kept).
3. `docker compose --profile assistant up -d --wait --remove-orphans`, then the existing health curl and the existing success and failure branches.

The `down -v` line lists `--profile seed --profile assistant` so a leftover seed container is removed too. `timeout-minutes` of the job becomes 180, with a comment saying the seed of 1.5 million resources takes most of it and that `SEED_TIMEOUT_MINUTES` (120 by default, in the seed service) fails sooner than the job does. The comments in the job that still describe loading the Northgate sample describe the TPAD dataset instead. The `.env` written to the host carries no seed variable: the Compose defaults (v3) apply; the variables stay available for a person who runs the stack by hand. Nothing else on the host changes: still one deploy path, no script copied to the host beyond the Compose bundle (which now contains `seed/`).

## Acceptance

1. In `release.yml`, within the `Deploy the Compose stack` step, these strings appear in this order, each once: `down -v --remove-orphans`, `up -d --wait postgres hfs`, `run --rm seed`, `--profile assistant up -d --wait --remove-orphans`, `curl -sf http://127.0.0.1:$WEB_PORT/health`.
2. The `run --rm seed` command is inside the `if [ "$FRESH_DEPLOY" = "true" ]` branch (or an equivalent single guard on `FRESH_DEPLOY`), and the `else` branch echoes that the seed was skipped because the data was kept.
3. On a seed failure the step runs `docker compose ps` and `docker compose logs --tail 40 hfs` and `exit 1` before the second `up`.
4. `jobs.deploy.timeout-minutes` is `180`; the `down -v` line contains `--profile seed --profile assistant`.
5. `grep -n -i "sample\|SEED_SAMPLES" .github/workflows/release.yml` prints nothing; `grep -n "TPAD" .github/workflows/release.yml` prints at least one comment line.
6. The `run:` script of the step passes `bash -n` when extracted to a file, and the workflow parses as YAML.
7. The bundle job still packages `infra/compose` as a whole (so `seed/load.sh` and `seed/views.json` travel in `titration-compose-<version>.tar.gz`): `tar -tzf` of a locally built bundle, made the way the `bundle` job makes it, lists `compose/seed/load.sh` and `compose/seed/views.json`, and the script keeps its executable bit inside the archive.

## Constraints

- Do not change the `images`, `runtimes`, `release` jobs or the `bundle` job's content beyond what acceptance 7 needs (expected: nothing).
- Keep the concurrency group, the `if` that excludes pre-releases, the secrets checks and the image cleanup as they are.
- No secret and no `.env` content is ever echoed; the seed's lines carry counts and URLs only (rule 12).
- English comments that say why, not what; keep the file's style.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The documents (ADRs, RELEASING.md, READMEs, skill): ticket 02.
- Running a deploy: the first release after the merge is the live check (epic scenario S2).

## Definition of done

- Acceptance 1 to 7 hold; the report quotes the ordered command lines.
- No dead code, no comment that describes removed behaviour.
- Nothing committed; the report lists the files touched.
