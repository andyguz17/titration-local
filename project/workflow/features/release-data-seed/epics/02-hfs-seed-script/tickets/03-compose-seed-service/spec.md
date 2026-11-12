# Ticket 03 · The Compose seed service

Feature: `release-data-seed` · Epic: `02-hfs-seed-script` · Size: S · Depends on: `02-hfs-seed-script/02-load-script`

## Read first

- `AGENTS.md` (rules 2, 3, 7, 13, 14)
- `.agents/skills/repo-hygiene/SKILL.md`
- `.claude/workflow/features/release-data-seed/brief.md` (decisions 5, 6, 9)
- `infra/compose/compose.yaml` (the `x-service` anchor, how `mcp` and `assistant` declare `profiles`, the `hfs` healthcheck, the removed `fhir-load` block's shape in `git log -p -- infra/compose/compose.yaml` if a reference is needed)
- `infra/compose/.env.example`, `infra/compose/README.md` (sections Profiles, Where the data lives)
- `.github/workflows/images.yml`, the `compose` job ("No image is latest" lists the images of every profile)
- `infra/compose/seed/load.sh` and `infra/compose/seed/views.json` (tickets 01 and 02)

## Requirement

The stack can load HFS with one command: `docker compose run --rm seed`. A service `seed` in `infra/compose/compose.yaml`, under profile `seed`, runs `infra/compose/seed/load.sh` from the official curl image pinned to an exact tag (for example `curlimages/curl:8.17.0`; the implementer picks a tag that exists and is at least two weeks old, never `latest`), with `restart: "no"`, the `seed/` folder mounted read-only at `/seed`, `depends_on: hfs: condition: service_healthy`, and the script's variables set from `.env` with the v3 defaults (`SEED_MANIFEST_URL`, `SEED_FILES_URL`, `SEED_EXPECTED_PATIENTS`, `SEED_TIMEOUT_MINUTES`; `HFS_URL` is `http://hfs:8080` and `HFS_TENANT` `northgate-health`, fixed, because the target is the stack's own HFS). `.env.example` documents the four variables in the file's style (one comment, the default). The compose README gets a short section "Load HFS" that says what the seed loads (Titration's view definitions and the TPAD synthetic dataset, 3,045 patients, from a public S3 bucket, no sign-in), the command, that the stack's `hfs` needs outbound internet, that it takes a while and ends with `seed: done`, and that running it again is harmless. The `images.yml` "No image is latest" step passes `--profile seed` too so the pinned curl tag is checked.

## Acceptance

1. Given `.env` from `.env.example` with passwords filled, when `docker compose -p release-data-seed -f infra/compose/compose.yaml --env-file <env> --profile seed config --services` runs, then `seed` is listed; without `--profile seed` it is not.
2. Given the same, when `docker compose ... --profile seed --profile assistant config --images` runs, then one image is the pinned curl image and no image tag is `latest`.
3. Given `docker compose -p release-data-seed ... up -d --wait postgres hfs` done, when `docker compose -p release-data-seed ... run --rm seed` runs with the defaults, then it exits 0 and its last line is `seed: done · 3045 patients · ...`.
4. Given that stack, when `docker compose -p release-data-seed ... run --rm --entrypoint sh seed -c 'curl -s -H "X-Tenant-ID: northgate-health" "http://hfs:8080/Patient?_summary=count&_total=accurate"'` runs, then it contains `"total":3045`.
5. `grep -n "SEED_MANIFEST_URL\|SEED_FILES_URL\|SEED_EXPECTED_PATIENTS\|SEED_TIMEOUT_MINUTES" infra/compose/.env.example` prints four lines, each with the v3 default.
6. `infra/compose/README.md` has a section about loading HFS that names `docker compose run --rm seed` and `seed: done`.
7. `grep -n "profile seed" .github/workflows/images.yml` prints the "No image is latest" command line.

## Constraints

- The service never publishes a port and never takes a host URL: it targets the stack's `hfs` only (same rule the removed loader followed).
- Keep the stack's one network and the `x-service` defaults; override only `restart`.
- Vocabulary (rule 9): "load", "seed"; never "import" or "sync" in the README or comments.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The release workflow: epic 03.
- Aspire: it keeps `fhir-load`; no `seed` resource in `apphost/`.

## Definition of done

- Acceptance 1 to 7 hold; the report states how long acceptance 3 took on the dev box (epic 03 sizes the deploy timeout from it).
- No dead configuration, no comment that repeats the YAML.
- Nothing committed; the report lists the files touched.
