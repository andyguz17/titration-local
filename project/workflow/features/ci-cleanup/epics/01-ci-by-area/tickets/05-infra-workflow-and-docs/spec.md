# Ticket 05 · Infra workflow and the docs

Feature: `ci-cleanup` · Epic: `01-ci-by-area` · Size: S · Depends on: `01-ci-by-area/01-web-workflow-and-setup-action`

## Read first

- `AGENTS.md` (rules 1, 3, 4, 8, 13, 15; the repo map row for `.github/`)
- `docs/decisions/0023-ci-release-and-compose-stack.md` and `docs/decisions/README.md` (index row and dated log paragraphs)
- `docs/decisions/0021-ingestion-authority-and-producer-contracts.md` (the amendment pattern: a dated `## Amendment (date): title` section, a Status line reading "Accepted, amended <date>", index row updated)
- `git show origin/main:.github/workflows/ci.yml` (the former `terraform` job, lines 293-310)
- `.agents/skills/pre-push/SKILL.md` (line 8 says CI runs the same checks; the area table keeps `check_dc.py` for mockups)
- `/home/andres/Helios/titration/.claude/workflow/features/ci-cleanup/brief.md` ("Decisions from the briefing", "Execution notes")

## Requirement

1. `.github/workflows/infra.yml`, `name: Infra`, same triggers, permissions, concurrency (`infra-${{ github.ref }}`) and runner as `web.yml`: a `terraform` job (checkout, `hashicorp/setup-terraform` pinned as before with `1.9.x` and `terraform_wrapper: false`, `terraform fmt -recursive -check infra/terraform`, then `init -backend=false` and `validate` in `infra/terraform/envs/dev`; timeout 10) and `ci` (`needs: [terraform]`, `if: always()`, the summary pattern).
2. ADR 0023 gets an amendment section dated 2026-10-29 that records, in this order: CI is five workflows by area (Web, Services, Packages, Images, Infra), each with `check` first where the area has one, the area's jobs after it, and a `ci` summary job; the required status checks for `main` are `Web / ci`, `Services / ci`, `Packages / ci`, `Images / ci`, `Infra / ci`, enabled by an admin, all five run on every pull request so none can hang; the artboards check left CI and remains in the pre-push gate for mockup changes; two local composite actions, `setup` and `build-image`, hold the shared steps, and `build-image` is the single definition of the image smoke for CI and release; the pre-push gate and CI still run the same commands, CI split by area; once a container registry is adopted, release promotes the images CI built instead of rebuilding them. The Status line becomes "Accepted, amended 2026-10-29" and the index row in `docs/decisions/README.md` matches; the README's dated log gets one paragraph.
3. `AGENTS.md`: the `.github/` row of the repo map names the five workflows, the two local actions and `release.yml`.
4. `.agents/skills/pre-push/SKILL.md`: the sentence that says CI runs the same checks says so by area (five workflows), without listing the commands twice.

## Acceptance

1. Given the branch is pushed, when the push finishes, then the pull request's checks list has `Infra / ci`, green, with `terraform` green before it.
2. Given ADR 0023, when it is read, then it has an amendment dated 2026-10-29 covering the six points above, Status "Accepted, amended 2026-10-29", and the index row says the same.
3. Given AGENTS.md, when the `.github/` row is read, then it lists `web.yml`, `services.yml`, `packages.yml`, `images.yml`, `infra.yml`, `release.yml` and `.github/actions/`.
4. Given the repo, when `grep -rn "artboards" .github/` runs, then nothing is found; `check_dc.py` is still named in the pre-push skill's area table.

## Constraints

- Rule 3: facts live in one place. The ADR holds the decision; AGENTS.md and the skill point at it in a sentence, they do not restate it.
- Rule 4: no versioned copies; amend ADR 0023 in place with the amendment pattern, do not create ADR 0025 for this.
- The pre-push skill's area table keeps the `check_dc.py` line for mockups.
- English only; no attribution trailers.

## Out of scope

- `RELEASING.md` and the release skill (ticket 03/01).
- Branch protection settings (an admin's job; the message is in the brief).

## Definition of done

- `infra.yml` parses as YAML.
- `git status --short` lists only `.github/workflows/infra.yml`, `docs/decisions/0023-ci-release-and-compose-stack.md`, `docs/decisions/README.md`, `AGENTS.md`, `.agents/skills/pre-push/SKILL.md`.
- Nothing committed; the report lists the files touched.
