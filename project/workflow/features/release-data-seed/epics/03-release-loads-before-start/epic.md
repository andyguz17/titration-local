# Epic 03 · The release loads HFS before the app starts

Feature: `release-data-seed` · Status: see `state.json`

## Goal

A release's `deploy` job leaves titration.heliossoftware.com the way the owner asked: every volume removed, the product empty (no analyses, templates, conversations, sources or transforms) and HFS holding the TPAD v3 dataset with Titration's view definitions, loaded and verified before the web answers. The job log shows the order (`postgres` and `hfs` up, `seed: done · 3045 patients`, the rest up, `titration <version> is running`); a failed load leaves the job red and the site down rather than up and empty. The ADRs, RELEASING.md, the infra READMEs and the release skill describe exactly this.

## Why this is one testable unit

The workflow file is a document a person can read and check for order and guards, and the next release is the live proof: the job log and the site show the outcome without any code. The scenarios below are split into what can be checked in the worktree today and what is checked on the first release after the merge.

## Start

For S1 and S3, from the worktree folder (`/home/andres/Helios/titration/.claude/worktrees/release-data-seed`), nothing needs to run. For S2, the person cuts the next release as `RELEASING.md` says, after the pull request is merged, and opens the run's `deploy` job on GitHub Actions.

```sh
node -e "console.log(require('yaml').parse(require('node:fs').readFileSync('.github/workflows/release.yml','utf8')).jobs.deploy['timeout-minutes'])"
```

Open: `.github/workflows/release.yml`, job `deploy`. Ready when: the command prints `180`.

## Scenarios

### S1 · The deploy job seeds between the two starts

- Given: the worktree at the epic's last commit
- When: the person reads the `Deploy the Compose stack` step of the `deploy` job
- Then: after `.env` is written and the fresh-deploy `down -v`, the step runs `up -d --wait postgres hfs`, then (only when `FRESH_DEPLOY` is `true`) `run --rm seed`, then `--profile assistant up -d --wait --remove-orphans`, then the health curl; a failed seed prints `docker compose ps` and the `hfs` logs and exits 1 before anything else starts; the word `sample` does not appear; `timeout-minutes` is 180

### S2 · The first release after the merge (live)

- Given: the pull request merged and a tag `vX.Y.Z` pushed as `RELEASING.md` says
- When: the `deploy` job runs
- Then: its log shows, in order, the two services becoming healthy, lines starting with `seed:` ending in `seed: done · 3045 patients · tpad-<id> · <n>s`, the remaining services starting, and `titration X.Y.Z is running`; opening https://titration.heliossoftware.com shows Analyses with no analysis, Sources with no source, and "Start from the data" in a new analysis lists six views whose sample rows are TPAD patients; the Assistant has no previous Conversation

### S3 · The documents describe the deploy

- Given: the worktree at the epic's last commit
- When: the person reads ADR 0025's last amendment, ADR 0024's amendment, `RELEASING.md`, `infra/README.md` and `infra/compose/README.md`
- Then: each says the host starts from empty volumes, the product stays empty, HFS is loaded with the TPAD dataset and Titration's views before the app starts, how long that takes and what to do when the job fails; none mentions a sample or `TITRATION_SEED_SAMPLES`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-deploy-job-order` | M | `02-hfs-seed-script/03-compose-seed-service`, `01-fhir-load-leaves-the-deployment/02-workflows-without-fhir-load` | `release.yml` `deploy`: start `postgres` and `hfs`, run the seed under the fresh-deploy guard, then start the rest; timeout 180; failure path |
| `02-release-docs` | S | `01-deploy-job-order` | ADR 0025 and 0024 amendments, ADR index line, RELEASING.md, infra READMEs, release skill, synthea-fixtures README pointer |
