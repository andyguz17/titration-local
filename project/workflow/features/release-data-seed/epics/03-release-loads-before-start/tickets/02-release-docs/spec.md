# Ticket 02 · The release documents describe the seed

Feature: `release-data-seed` · Epic: `03-release-loads-before-start` · Size: S · Depends on: `03-release-loads-before-start/01-deploy-job-order`

## Read first

- `AGENTS.md` (rules 3, 4, 8, 9, 13)
- `.claude/workflow/features/release-data-seed/brief.md` (Understanding, every decision)
- `docs/decisions/0025-release-deploys-to-titration-heliossoftware.md` (the 2026-10-30 amendment and the one-sentence note ticket 01/03 added)
- `docs/decisions/0024-synthea-fixtures-committed-modules.md`, `docs/decisions/README.md` (the dated log at the end)
- `RELEASING.md` (steps 3 to 5), `.agents/skills/release/SKILL.md`
- `infra/README.md` (variables table, the paragraph on redeploying), `infra/compose/README.md` (sections Load HFS, Where the data lives)
- `packages/synthea-fixtures/README.md` (the `$bulk-submit` recipe section)
- `.github/workflows/release.yml`, job `deploy` (ticket 01, the truth to describe)

## Requirement

Every document that describes the deploy says what it does now, in plain words, dated, edited in place:

- **ADR 0025** gets a second amendment, dated the day it is written, titled so a reader sees the change (the sandbox starts empty and HFS holds the TPAD dataset): no sample, `TITRATION_SEED_SAMPLES` gone, the product database created without samples, the deploy's order (`postgres` and `hfs`, the seed, the rest), what the seed loads (Titration's six view definitions and the Library, the TPAD v3 dataset from the public S3 manifest through HFS `$bulk-submit`, 3,045 patients and 1,511,579 resources, ids kept, under the Organization `northgate-health`), that the web answers only after the count is verified, the job timeout of 180 minutes, that a failed seed leaves the host down until the job is re-run, and that `TITRATION_FRESH_DEPLOY=false` keeps the data and skips the seed. The one-sentence note from ticket 01/03 is replaced by this amendment. The future owner of the views is pending row 152; HIE replacing the direct load is row 153.
- **ADR 0024** gets a dated amendment: the dataset described by `packages/synthea-fixtures` (its committed manifest) is now what the release loads into the sandbox; the package itself is still a development tool, and its README's recipe is implemented by `infra/compose/seed/load.sh`.
- **`docs/decisions/README.md`** gets one dated log line for the two amendments.
- **`RELEASING.md`** step 3 says what the `deploy` job does and how long to expect (the seed is most of it), step 4 adds what to look for in the job log (`seed: done · 3045 patients`) and on the site (empty Analyses, six views under Start from the data), step 5 says that a failed seed leaves the host down and that re-running the job wipes and loads again. The release skill mirrors it in its own words.
- **`infra/README.md`**: the `TITRATION_FRESH_DEPLOY` row says `false` also skips the seed; the redeploy paragraph says each deploy loads the TPAD dataset into HFS and leaves the product empty.
- **`infra/compose/README.md`**: the Load HFS section (ticket 02/03) says the hosted release runs it automatically; Where the data lives says the hosted host is wiped on every release.
- **`packages/synthea-fixtures/README.md`**: one sentence before the recipe pointing to `infra/compose/seed/load.sh` as the maintained form of it.

## Acceptance

1. `grep -n "^## Amendment" docs/decisions/0025-release-deploys-to-titration-heliossoftware.md | wc -l` prints `2`, and the second amendment contains `3,045`, `$bulk-submit`, `northgate-health`, `180`, `TITRATION_FRESH_DEPLOY`, `152` and `153`.
2. `grep -n -i "sample" docs/decisions/0025-release-deploys-to-titration-heliossoftware.md` prints only lines inside the first (2026-10-30) amendment and the decision text that predates it, none in the second amendment.
3. `grep -n "^## Amendment" docs/decisions/0024-synthea-fixtures-committed-modules.md | wc -l` prints `1`, and the amendment names `infra/compose/seed/load.sh`.
4. `tail -2 docs/decisions/README.md` includes a dated line naming ADR 0024 and ADR 0025 and `release-data-seed`.
5. `grep -n "seed: done" RELEASING.md .agents/skills/release/SKILL.md | wc -l` is at least `2`; `grep -n -i "TPAD" RELEASING.md infra/README.md infra/compose/README.md | wc -l` is at least `3`.
6. `grep -n "TITRATION_FRESH_DEPLOY" infra/README.md` prints a row that contains `seed`.
7. `grep -n "infra/compose/seed/load.sh" packages/synthea-fixtures/README.md | wc -l` is at least `1`.
8. No file in the list says `import` or `sync` for moving data (rule 9), except the literal HFS parameter `import-mode` inside a command.

## Constraints

- Edit in place, dated lines; no new ADR (the decision exists in 0025; this is how it is carried out).
- Plain words for a non-technical reader where the file is a runbook; the ADR can be precise.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Changing `docs/design/05-pending.md` rows 152 and 153 (they stay open) or the Explore brief.
- Any code or workflow change.

## Definition of done

- Acceptance 1 to 8 hold.
- No sentence describes behaviour that no longer exists.
- Nothing committed; the report lists the files touched.
