# Ticket 01 · ADR 0023 and the repo texts about CI

Feature: `ci-release-compose` · Epic: `01-service-images` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 3, 7, 8, 13, 19; the status line and the `.github/` and `infra/` rows of the map)
- `docs/decisions/README.md` (format of the index, the "Open, to be decided" section)
- `docs/decisions/0006-aspire-for-local-orchestration.md`, `0007-terraform-local-modules-and-envs.md`, `0011-postgresql-for-service-persistence.md`, `0016-product-first-assistant-deferral.md`, `0019-analysis-runs-execution.md`, `0022-transform-execution-in-python-runtime.md` (what the new ADR builds on; one of them as the model for the file's structure)
- `README.md` (the `.github/` row and the Status section)
- `.agents/skills/pre-push/SKILL.md` (the sentence "There is no CI yet")
- `/home/andres/Helios/titration/.claude/workflow/features/ci-release-compose/brief.md` (the decisions to record)

## Requirement

A new ADR, `docs/decisions/0023-ci-release-and-compose-stack.md`, records the six briefing decisions and the "given" items of the feature brief as one architecture decision: GitHub Actions on standard runners with two workflows (`ci.yml` on pull requests and pushes to `main`, `release.yml` on tags `v*`) modelled on HIE's; one container image per deployable, built from the repository root, named `titration/<service>:<version>`, non-root, pinned base images, OCI labels; the Compose file under `infra/compose/` as the deployment artifact of the full stack while Aspire stays the local development path (ADR 0006 is not reversed, its scope is stated); HFS on PostgreSQL in its own database and role; the in-repo Python runtime images built by Compose and launched through the host's Docker socket; the external python-runtime service joining with the feature that consumes it; the Release as installable files (images as `tar.gz` with sha256 and a Compose bundle) with no registry and no deploy yet, and what the next steps are (registry push job, deploy job, Dependabot).

The index `docs/decisions/README.md` gets the ADR's row, and its open item about dependency updates says CI now exists. The texts that said CI does not exist yet are updated to the truth: the status line and the `.github/` row of `AGENTS.md`, the `.github/` row and the Status section of `README.md`, and the "There is no CI yet" sentence of `.agents/skills/pre-push/SKILL.md` (the gate is now what CI runs; it stays the local gate before pushing).

## Acceptance

Observable statements; the validator checks them from the outside.

1. `docs/decisions/0023-ci-release-and-compose-stack.md` exists, in English, with the headings the other ADRs use (at least Context, Decision, Consequences) and a Status line with the date 2026-10-28.
2. The ADR names: `infra/compose/`, `.github/workflows/ci.yml`, `.github/workflows/release.yml`, `titration/<service>:<version>`, ADR 0006, ADR 0022, "registry", "Dependabot".
3. `docs/decisions/README.md` has a row for 0023 in the same format as the row for 0022.
4. `grep -rn "CI arrives later\|CI are not set yet\|CI come next\|There is no CI yet" AGENTS.md README.md .agents/skills/pre-push/SKILL.md` prints nothing.
5. `AGENTS.md` and `README.md` still list `.github/` in their maps, now describing the pull request template and the two workflows.
6. No file is added to the repository root; `git status --short` shows only the files above.

## Constraints

- English, plain sentences, no file duplicated: facts about how a workspace runs stay in its README; the ADR links, it does not copy.
- Do not create `RELEASING.md` or any other root file (rule 7); the release procedure is a later ticket's skill.
- Do not edit `05-pending.md` (its row for this feature is already committed on the branch).
- Follow the existing structure of the ADR folder; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Writing any Dockerfile, workflow or Compose file.
- Deciding the registry or the deploy target; the ADR records them as next steps.

## Definition of done

- Acceptance statements 1 to 6 hold.
- `pnpm check` is unaffected (documentation only); the report says so.
- No dead text, no "TODO", no comment that repeats the content.
- Nothing committed; the report lists the files touched.
