# Ticket 02 · The load script

Feature: `release-data-seed` · Epic: `02-hfs-seed-script` · Size: M · Depends on: `02-hfs-seed-script/01-views-bundle-file`

## Read first

- `AGENTS.md` (rules 2, 7, 8, 9, 12, 13)
- `.agents/skills/repo-hygiene/SKILL.md`
- `.claude/workflow/features/release-data-seed/brief.md` (decisions 5, 7, 8, 9)
- `packages/synthea-fixtures/README.md`, the section with the `$bulk-submit` curl recipe (the three requests, the `import-mode replace` parameter, the 10 polls per 60 seconds limit, `Retry-After`, "searchable a few minutes later")
- `packages/synthea-fixtures/manifest/manifest.json` (the v3 manifest: 24 files, 1,511,579 resources, Patient count 3,045)
- `docs/modules/05-sources/new-source-fhir-server/hfs-qualification.md`, rows "Bulk kickoff/status/receipt pagination" and "Bulk identity/access/throttling"
- `packages/fhir-load/src/load.ts` (how the views Bundle is POSTed today: `POST <base>/` with `X-Tenant-ID` and `Content-Type: application/fhir+json`)
- `infra/compose/seed/views.json` (ticket 01)
- `infra/compose/compose.yaml`, the `hfs` service (the image has no curl: the script runs elsewhere, against HFS over HTTP)

## Requirement

`infra/compose/seed/load.sh` is a POSIX `sh` script that needs only `sh` and `curl` (no jq, no bash features, no package installs), so it runs in the official curl image, in Git Bash on Windows and on the deploy host. It reads its inputs from environment variables with defaults:

| Variable | Default | Meaning |
|---|---|---|
| `HFS_URL` | `http://hfs:8080` | HFS base URL |
| `HFS_TENANT` | `northgate-health` | Sent as `X-Tenant-ID` on every request |
| `SEED_MANIFEST_URL` | `https://hfs-tpad-synthetic-data.s3.amazonaws.com/public/tpad/2026-10-22-v3/ndjson/manifest.json` | Bulk Data manifest HFS pulls |
| `SEED_FILES_URL` | `https://hfs-tpad-synthetic-data.s3.amazonaws.com/public/tpad/2026-10-22-v3/ndjson` | `fhirBaseUrl` parameter of the submission |
| `SEED_EXPECTED_PATIENTS` | `3045` | Patients that must be countable at the end |
| `SEED_VIEWS_FILE` | `views.json` next to the script | The Bundle of ticket 01 |
| `SEED_TIMEOUT_MINUTES` | `120` | Whole-run limit, from the first request |

It does, in order, printing one `seed: ...` line per step and nothing else:

1. Waits until `GET $HFS_URL/health` answers 200 (polling every 5 seconds within the timeout).
2. `POST $HFS_URL/` with the views Bundle; HFS must answer 200 with a Bundle. Running it again is harmless (every entry is a `PUT` with a fixed id).
3. `POST $HFS_URL/$bulk-submit` with the `in-progress` Parameters of the recipe: a `submitter` identifier, a `submissionId` unique per run (`tpad-<unix seconds>`), `manifestUrl`, `fhirBaseUrl`, and the `import` part with `https://helios.software/import-mode` = `replace` so ids are kept. Expected 200.
4. `POST $HFS_URL/$bulk-submit` with the `completed` status for the same submission. Expected 200.
5. `POST $HFS_URL/$bulk-submit-status` for the submission; expected 202 with a `Content-Location`. Polls that URL with `GET` until it answers 200, waiting the `Retry-After` the server sends and never less than 6 seconds (10 polls per 60 seconds is the limit), within the timeout.
6. Reads the final status manifest: if its `error` list has any entry, fails and prints the first error entry's `url`; otherwise prints the number of output entries and the sum of their counts.
7. Polls `GET $HFS_URL/Patient?_summary=count&_total=accurate` with the tenant header every 10 seconds until the answer's `total` equals `SEED_EXPECTED_PATIENTS`, within the timeout (HFS indexes after the status is final, so the count lags).
8. Prints `seed: done · <patients> patients · <submission id> · <elapsed>s` and exits 0.

Any failure prints `seed: FAILED <step>: observed <x>, expected <y>` (one line, the step's name, the HTTP status or value seen and the one expected) and exits 1. A timeout is a failure that names the step it was waiting on. No request body, no resource content and no header value is ever printed; the lines carry URLs, statuses, counts and ids only (rule 12). Every curl call has a connect timeout and a maximum time so a hung HFS cannot stall the script past `SEED_TIMEOUT_MINUTES`.

## Acceptance

1. Given an empty HFS and a manifest listing only the dataset's `Patient.ndjson` (3,045) reachable by HFS, when the script runs with `SEED_EXPECTED_PATIENTS=3045`, then it exits 0, its last line starts with `seed: done` and contains `3045 patients`, and `GET /Patient?_summary=count&_total=accurate` with `X-Tenant-ID: northgate-health` contains `"total":3045`.
2. Given that HFS, then `GET /ViewDefinition?_summary=count` with the tenant header answers `"total":6` and `GET /Library?_summary=count` answers `"total":1`.
3. Given that HFS already loaded, when the script runs again with the same inputs, then it exits 0 with the same count (a new submission id; nothing duplicated).
4. Given a manifest URL that answers 404, when the script runs, then it exits 1, its last line starts with `seed: FAILED` and names the step (the status manifest's error list or the submission), and the elapsed time is under the timeout.
5. Given `SEED_EXPECTED_PATIENTS=1` and `SEED_TIMEOUT_MINUTES=1` against the loaded HFS, when the script runs, then it exits 1 with a line containing `observed 3045` and `expected 1`.
6. Given HFS unreachable (wrong port), when the script runs with `SEED_TIMEOUT_MINUTES=1`, then it exits 1 within about one minute naming the health step.
7. `sh -n infra/compose/seed/load.sh` exits 0, and the script has no `#!/bin/bash`, no `[[`, no `local` keyword and no `jq`.

## Constraints

- Parse JSON with `grep`/`sed` on the few fields needed (`Content-Location` header, `"total"`, the `error` list and its first `url`, `Retry-After`); the manifests are the formats shown in `packages/synthea-fixtures/README.md` and the HFS qualification. Say in a one-line comment at the top of the script which fields it reads and why there is no jq.
- No secrets, no PHI: the dataset is synthetic, but the rule is the same; print counts and URLs only.
- The script lives at `infra/compose/seed/load.sh` with LF line endings and the executable bit (`git update-index --chmod=+x` after adding; mention it in the report so the committer keeps it).
- Vocabulary (rule 9): the script and its lines say "load", "seed", "receiving"; never "import" or "sync", except the literal HFS parameter name `import-mode`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Compose service and `.env.example` variables: ticket 03.
- Downloading or unzipping the dataset: HFS pulls it.
- Wiping HFS: the deploy starts from empty volumes (epic 03); the script never deletes.

## Definition of done

- Acceptance 1 to 7 hold; the report quotes the `seed: done` line and the two `seed: FAILED` lines seen.
- No dead code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched and the file added.
