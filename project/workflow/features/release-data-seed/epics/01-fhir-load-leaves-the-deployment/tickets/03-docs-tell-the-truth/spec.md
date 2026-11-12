# Ticket 03 · The documents tell the truth

Feature: `release-data-seed` · Epic: `01-fhir-load-leaves-the-deployment` · Size: S · Depends on: `01-fhir-load-leaves-the-deployment/02-workflows-without-fhir-load`

## Read first

- `AGENTS.md` (rules 3, 4, 8, 13)
- `.claude/workflow/features/release-data-seed/brief.md` (Understanding, decisions 1 and 4)
- `RELEASING.md` (Overview; steps 2, 3 and 4: "six deployables", "sixteen assets", the `fhir-load --help` smoke test)
- `.agents/skills/release/SKILL.md`
- `infra/README.md` (the secrets and variables table: `TITRATION_SEED_SAMPLES`; the paragraph after it)
- `infra/compose/README.md` (sections Profiles, Where the data lives, Stop and remove)
- `README.md` (the `packages/` row), `CONTRIBUTING.md`, `packages/README.md`, `packages/fhir-load/README.md`
- `docs/decisions/0023-ci-release-and-compose-stack.md`, `docs/decisions/README.md`

## Requirement

Every document that described the release, the stack or the loader says what is true after tickets 01 and 02: the release ships five deployables (`titration`, `ingest`, `web`, `assistant`, `mcp`) plus the runtimes archive and the Compose bundle, fourteen assets with their checksums; the smoke test of every image is `/health`; the Compose stack has one profile, `assistant`; there is no `SEED_SAMPLES`, no `TITRATION_SEED_SAMPLES` and no sample loaded on the host; `fhir-load` is a development tool run under Aspire or by hand (`pnpm --filter @titration/fhir-load generate|load`), never built as an image. ADR 0023 gets a dated amendment line if it counts images or names `fhir-load`; `docs/decisions/README.md` gets one dated log line naming this change. ADR 0025's amendment of 2026-10-30 still says the sample is loaded on every deploy: leave it, with one dated sentence under it saying that epic 03 of this feature (`feat/release-data-seed`) replaces the sample with the TPAD dataset, so a reader is not misled between commits.

## Acceptance

1. `grep -rn -i "six deployables\|sixteen\|six images\|six service images\|--profile sample\|profile \`sample\`\|SEED_SAMPLES\|TITRATION_SEED_SAMPLES\|fhir-load --help\|fhir-load\` must run" RELEASING.md infra/README.md infra/compose/README.md .agents/skills/release/SKILL.md README.md CONTRIBUTING.md packages/README.md packages/fhir-load/README.md docs/decisions/0023-ci-release-and-compose-stack.md` prints nothing.
2. `RELEASING.md` contains the words `five deployables` and `fourteen assets` (or `fourteen files`), and names the five.
3. `infra/compose/README.md` section Profiles shows only the `assistant` profile command; the section Where the data lives still names the three volumes.
4. `infra/README.md`'s table has no `TITRATION_SEED_SAMPLES` row and still has `TITRATION_FRESH_DEPLOY`.
5. `packages/fhir-load/README.md` says in one sentence that it is run under Aspire or by hand and is never built as an image or deployed.
6. `docs/decisions/README.md` ends with a dated line (2026-10-30) saying `fhir-load` left the release and the Compose stack (`feat/release-data-seed`).
7. ADR 0025's amendment section has one dated sentence saying the sample load is replaced by the TPAD dataset in this feature's epic 03.

## Constraints

- Edit in place with dated lines; no versioned copies of documents (rule 4).
- Do not describe the seed step, the new `seed` service or the deploy order here: that is epic 03's ticket 02. This ticket removes falsehoods and counts; it does not announce what is not built yet, except the one sentence in ADR 0025.
- English, plain words; the vocabulary of rule 9 (never "import" or "sync" for data).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- ADR 0024's amendment and the full ADR 0025 amendment: epic 03.
- Any code or workflow change.

## Definition of done

- Acceptance 1 to 7 hold.
- No sentence describes behaviour that no longer exists.
- Nothing committed; the report lists the files touched.
