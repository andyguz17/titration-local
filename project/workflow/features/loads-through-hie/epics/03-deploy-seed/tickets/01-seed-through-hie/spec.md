# Ticket 01 · The deploy seed loads the dataset through an HIE source

Feature: `loads-through-hie` · Epic: `03-deploy-seed` · Size: L · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 12, 13, 15)
- `.agents/skills/pre-push/SKILL.md` (the compose check)
- `/home/andres/Helios/titration/.claude/workflow/features/loads-through-hie/brief.md`
- `infra/compose/seed/load.sh` (whole), `infra/compose/compose.yaml` (services `hfs`, `hie`, `seed`), `infra/compose/hie/hie.yaml`, `infra/compose/.env.example`, `infra/compose/README.md` ("Load HFS", "The engine's encryption key")
- `.github/workflows/release.yml` (deploy job: lines near 257-271 start `postgres hfs`, then `run --rm seed`)
- `apps/web/src/stores/folder-source.ts` (`s3Of`, `deliveryOf`) and `apps/web/src/services/hie/types.ts` (`HieS3`, `anonymous`, `HieDelivery`, the source read and loads)
- `apphost/README.md`, "Public buckets, bulk delivery and verify" (HIE 0.3.0 on a public bucket)
- `packages/synthea-fixtures/README.md` (the TPAD bucket layout and manifests)
- `docs/decisions/0025-release-deploys-to-titration-heliossoftware.md` (amendments 2026-10-30 and 2026-11-12), `docs/design/05-pending.md` row 153

## Requirement

`docker compose run --rm seed` stops submitting the dataset to HFS itself. It waits for HFS and HIE, creates in HIE the S3 source `tpad-synthetic-data`, named "TPAD synthetic data" (the public bucket and prefix of the dataset, read anonymously and read-only, FHIR NDJSON with no transform, handed to the FHIR server in bulk from the source's own objects, no expected arrival), waits until HFS holds `SEED_EXPECTED_PATIENTS` Patients, then checks every resource type of the dataset's manifest against HFS's count. The deploy starts HIE before the seed. Verified on 2026-11-25: HIE 0.3.0 lists the 24 objects of `hfs-tpad-synthetic-data` under `public/tpad/2026-11-12-v5/ndjson/` with `anonymous: true` and region `us-east-1`.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a fresh Compose stack with `postgres`, `hfs` and `hie` up, when the seed runs with its defaults, then it exits 0 and its log holds, in order, a line that the source `tpad-synthetic-data` was created, a line `resource counts match the manifest: 24 of 24`, and `seed: done · 3475 patients`.
2. After it, `GET /api/sources/tpad-synthetic-data` on HIE shows the source with no `expect_every`, a `freshness` that is not `late`, and no rejected record; HFS holds 3475 Patients under the Organization `northgate-health`.
3. Given the source already exists (the seed is run again on the same volumes), then the seed does not fail on the create, waits and checks as before, and loads nothing twice.
4. Given the engine reports a failed or unreadable load, a rejected record, or the deadline `SEED_TIMEOUT_MINUTES` passes, then the seed prints `seed: FAILED <what>: observed <x>, expected <y>` and exits non-zero.
5. `docker compose config -q` passes with `--profile seed`; the `seed` service waits for `hie` as well as `hfs`; `release.yml` starts `hie` with `postgres` and `hfs` before `run --rm seed`.
6. The seed never posts a resource, a Bundle or `$bulk-submit` to HFS; it only reads counts from it.

## Constraints

- `load.sh` stays `sh` and `curl` only (the curl image, Git Bash and the deploy host share nothing else); no JSON tool.
- The dataset is named by variables with the v5 defaults: the bucket, the prefix, the region and `SEED_MANIFEST_URL` for the counts; `SEED_FILES_URL` goes if nothing reads it. `infra/compose/.env.example` and the README's variable list follow in this ticket (rule 13); the ADR and RELEASING.md follow in ticket 03.
- The body sent to HIE is the one the web sends for a public bucket with no transform (`anonymous: true`, `read_only: true`, delivery `bulk_submit` from `source_objects`). No AWS credential and no `HIE_SECRET_KEY` are needed for a public bucket.
- HIE writes without `X-Tenant-ID`; HFS's `HFS_DEFAULT_TENANT` puts it under `northgate-health` (ADR 0027 point 4). The seed's reads keep sending the Organization header.
- The views steps of the script (publishing the Bundle, `--check-views`, the per-view checks) are removed by ticket 02 of this epic; in this ticket leave them working or remove them only if the script cannot otherwise run, and say which in the report.
- Log lines carry ids and counts only.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Changing the dataset version or its expected counts.
- A way to remove the source.
- Running a deploy or pushing a tag (a feature never forces a release).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `docker compose -f infra/compose/compose.yaml --profile seed config -q` with the password variables set, and `sh -n infra/compose/seed/load.sh` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
