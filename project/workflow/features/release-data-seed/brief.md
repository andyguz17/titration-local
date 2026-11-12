# Release data seed: the sandbox starts empty and HFS holds the TPAD dataset

Slug: `release-data-seed` · Created: 2026-10-30 · Branch: `feat/release-data-seed` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/release-data-seed`

## Request

Translated from Spanish:

> We recently merged and deployed Titration for the first time and are cleaning the repo, adding missing pieces and joining services. Today we must get data loading right. The deploy ships the ingest service, which is not quite right: ingest only serves local development to load test data into HFS, so it should not be deployed as an artifact. Second, the repo must start clean, with no data: on the deploy to main the pipeline must always wipe the old data (deliberate, it is a sandbox). After wiping, we want to load test data generated with Synthea; there was a proof of concept producing test data and until now we had ingest for that. So the idea is: before the deploy, in the pipeline, wipe the databases, then load data directly into HFS. The data is described in the shared message: TPAD synthetic data v3 (3,045 patients, ~1.5M FHIR resources), NDJSON with a Bulk Data manifest and FHIR Bundles, in a public S3 bucket, no login. Study it well before proposing.

Clarified during the briefing: the correct future path is sources → transforms → HFS through HIE; until then, every release loads Doug's dataset straight into HFS. What a person sees the first time they open a new deploy is only that data: no analyses, no templates, no conversations, no sources. Loading runs only after a release, never on pull requests.

## Understanding

Every release of Titration already starts the hosted sandbox from empty volumes (ADR 0025, amended 2026-10-30), but today it then loads the fictional Northgate sample through the development loader `fhir-load`. When this feature is done, the release deploys five images instead of six, the sandbox's product data stays empty (no analyses, templates, conversations, sources or transforms), and HFS holds the TPAD v3 synthetic dataset (3,045 patients, 1,511,579 resources) under the Organization `northgate-health`, loaded by HFS itself from the public S3 manifest through `$bulk-submit` before the web is reachable. The six Titration view definitions and the `sql-view` Library that Analysis reads are published to HFS in the same step, because without them no analysis a person creates later can run. A person never opens a deployed version that has no data: the site answers only once the load is verified.

## Scope

In:
- `fhir-load` is no longer a release image, a Compose service or a CI image; it stays a development package for Aspire.
- The release no longer offers `TITRATION_SEED_SAMPLES` and the Compose stack no longer has a `sample` profile or `SEED_SAMPLES`; a new product database is created without samples.
- A seed step (`infra/compose/seed/`) that any person can run against any HFS: publishes the views Bundle, starts the `$bulk-submit` of a manifest URL, waits for the final status, verifies the Patient count under the tenant, and exits 0 or 1 with one observed-versus-expected line.
- The committed views Bundle is checked in CI against what `fhir-load` generates, so it cannot drift.
- The release's `deploy` job starts `postgres` and `hfs` first, runs the seed, and only then starts the rest of the stack and checks health.
- ADRs 0024 and 0025, RELEASING.md, the infra and compose READMEs and the release skill say what the deploy does now.

Out:
- Removing or deprecating `services/ingest`: it is the product's receiving service (ADR 0021), still read by Sources and Transforms (pending row 151); its retirement in favour of HIE (ADR 0026) is a separate decision (pending row 153).
- Loading the dataset under Aspire for local development: Aspire keeps `fhir-load` and the Northgate sample. The seed script can be pointed at a local HFS by hand.
- Baking the loaded data into an image or a database dump: rejected in the briefing as too much for a temporary mechanism.
- Changing what `ProductDatabase__SeedSamples` seeds in `services/titration`: the deployed value is `false`, which already removes the sample analyses and seeds nothing.
- Explore's "Yours" view definitions and the product owning the base view catalog at startup (pending row 152).

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | "ingest" or "fhir-load": which leaves the deployment? | `fhir-load` (the test-data loader) leaves release, Compose and CI images; `services/ingest` stays deployed unchanged | ingest is the product's receiving service used by the Sources FHIR-server feature; removing it breaks the sandbox. Its deprecation once HIE covers sources → transforms → HFS is a separate ADR |
| 2 | When does the wipe and load run? | Only in the `deploy` job of a release (tag `v*`), never on pull requests or on `main` | `main` only runs CI; the deploy is the release (ADR 0023/0025) |
| 3 | What is erased on each release? | Everything: every named volume (`postgres-data`, `titration-documents`, `hie-data`) | A sandbox starts from zero; partial wipes leave runs pointing at data that no longer exists. Already the behaviour of `TITRATION_FRESH_DEPLOY=true` on `main` since 2026-10-30 |
| 4 | What does a person see the first time they open a new deploy? | Only Doug's TPAD data in HFS: no analyses, templates, conversations, sources or transforms | Owner's explicit instruction. `SeedSamples=false` on a new product database removes the sample analyses and seeds nothing; templates are not seeded (row 145) |
| 5 | How is the dataset loaded, and by what? | HFS `$bulk-submit` of the S3 manifest (`.../2026-10-22-v3/ndjson/manifest.json`), run by a curl script in a pinned curl image; not `fhir-load` | HFS downloads the 24 NDJSON files itself and keeps the ids; the recipe already exists in `packages/synthea-fixtures/README.md`; no download, unzip or 3,045 POSTs from Node; fewer pieces to delete when HIE replaces it |
| 6 | How is a window with an empty app avoided? | The deploy starts `postgres` and `hfs`, seeds, verifies, and only then starts `titration`, `hie`, `web`, `mcp`, `assistant` | While loading, the site does not answer; nobody sees it empty. A pre-baked database dump (zero downtime) was rejected as too much for a temporary mechanism |
| 7 | Do the six view definitions go in? | Yes, published by the seed step from a committed JSON that CI checks against `fhir-load generate` | They are product, not data: the Explore brief says Titration's own definitions ship with each release, read-only; without them Analysis lists no views and nothing runs. Pending row 152 moves their creation into the service later |
| 8 | What if the load fails? | The `deploy` job is red and the site stays down (only `postgres` and `hfs` running); the person re-runs the job, which wipes and loads again | Down is better than empty; ADR 0025's amendment already accepted a host with no running version after a failed fresh deploy |
| 9 | Which dataset and what is verified? | v3, 3,045 Patients counted under tenant `northgate-health` after the final status; the status manifest has no error entries | Doug: "v3 is the one to use"; the Patient count is the cheapest exact proof that the data is searchable |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `infra/compose` | `fhir-load` service and `sample` profile removed; new `seed/` folder (script, views Bundle) and `seed` service; README | `infra/compose/README.md`, `infra/compose/compose.yaml`, `infra/compose/.env.example`, `.agents/skills/repo-hygiene/SKILL.md` |
| `.github/workflows`, `.github/actions` | `images.yml` and `release.yml` matrices without `fhir-load`; the `deploy` job order; the `--help` smoke branch of `build-image` | `.github/workflows/release.yml`, `.github/workflows/images.yml`, `.github/actions/build-image/action.yml`, `docs/decisions/0023-ci-release-and-compose-stack.md`, `docs/decisions/0025-release-deploys-to-titration-heliossoftware.md` |
| `packages/fhir-load` | Dockerfile removed; a `views` command writes the committed Bundle; a test keeps the committed file current | `packages/fhir-load/README.md`, `packages/fhir-load/src/cli.ts`, `packages/fhir-load/src/generate.ts`, `packages/fhir-load/src/views.ts`, `packages/fhir-load/src/views.test.ts` |
| `packages/synthea-fixtures` | The documented `$bulk-submit` recipe is the contract the script implements | `packages/synthea-fixtures/README.md` (section with the curl recipe), `packages/synthea-fixtures/manifest/manifest.json` |
| `docs/decisions`, `RELEASING.md`, `infra/README.md`, `.agents/skills/release` | Truth after the change (AGENTS.md rule 13) | `docs/decisions/0024-synthea-fixtures-committed-modules.md`, `docs/decisions/0025-release-deploys-to-titration-heliossoftware.md`, `docs/decisions/README.md`, `RELEASING.md`, `infra/README.md`, `.agents/skills/release/SKILL.md` |
| HFS (external, read-only) | `$bulk-submit` honours `X-Tenant-ID`; no `$import`; 10 status polls per 60 s | `docs/modules/05-sources/new-source-fhir-server/hfs-qualification.md` (rows "Bulk kickoff/status/receipt pagination", "Bulk identity/access/throttling"), `docs/design/05-pending.md` row 64 |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-fhir-load-leaves-the-deployment` | Compose, CI and release without `fhir-load`, the `sample` profile or `SEED_SAMPLES`; docs tell the truth | 3 |
| `02-hfs-seed-script` | One script, runnable by anyone against any HFS, publishes the views and the TPAD dataset and ends with a verified count or a clear error; a Compose service runs it | 3 |
| `03-release-loads-before-start` | The release's `deploy` job seeds HFS before the app is reachable, and the ADRs and runbooks describe it | 2 |

## Design gaps recorded

Rows 152 and 153 added to `docs/design/05-pending.md` (committed on `feat/release-data-seed`):
- 152: the base view catalog (six ViewDefinitions and the `sql-view` Library) should be created by the titration service at startup, per Organization, instead of a committed Bundle loaded by the seed; the Explore brief says Titration's definitions ship with each release.
- 153: `services/ingest` is on its way out once HIE (ADR 0026) covers sources → transforms → HFS; the retirement needs its own ADR and the Sources and Transforms pages moved off it (row 151).

## Open questions

None. The briefing does not end with open questions.
