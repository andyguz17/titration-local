# Ticket 03 · ci.yml: images, Compose, Terraform and artboards

Feature: `ci-release-compose` · Epic: `03-ci-workflow` · Size: S · Depends on: `03-ci-workflow/02-ci-tests`, `02-compose-stack/04-compose-readme-and-config-check`

## Read first

- `AGENTS.md` (rule 15 and the artboards line of the Commands section)
- `.agents/skills/pre-push/SKILL.md` (the area checks: Terraform `fmt -recursive -check` and `init -backend=false && validate` in each env; `check_dc.py` per module folder)
- `.github/workflows/ci.yml` as left by ticket 02
- The six Dockerfiles (`services/titration`, `services/ingest`, `apps/web`, `services/assistant`, `services/mcp`, `packages/fhir-load`) and their health endpoints (epic 01 specs: `/health` on 5162, 5163, 3000, 5160; the web `/health` on 80; fhir-load is a command, smoke is `--help` or the command its README names)
- `infra/compose/compose.yaml`, `.env.example`, `infra/compose/README.md` (which variables `config` requires)
- `infra/terraform/envs/dev` and `infra/README.md` (Terraform version if pinned), `docs/design/mockups/README.md` (the module folders `check_dc.py` validates and how it is invoked)
- HIE's `ci.yml` `image` job (build then smoke then remove)

## Requirement

Four more jobs in `ci.yml`, independent of the others:

- `images`: a matrix over the six images (`titration`, `ingest`, `web`, `assistant`, `mcp`, `fhir-load`) with the Dockerfile path per entry; `docker/setup-buildx-action` and `docker/build-push-action` with `push: false`, `load: true`, `cache-from: type=gha`, `cache-to: type=gha,mode=max`, build args `VERSION=ci-${{ github.run_id }}` and `REVISION=${{ github.sha }}`, tag `titration/<name>:ci`; then a smoke step per entry: run the container with its port published and `curl --fail --retry 20 --retry-delay 3 --retry-all-errors` its health URL (for fhir-load: run the container with the argument its README names for help/usage and expect exit 0); print the health body; remove the container `if: always()`. The job name in the run is `images (<name>)`.
- `compose`: `docker compose -f infra/compose/compose.yaml config -q` with every required variable set to a dummy value in the step's `env:` (passwords `ci`, `DOCKER_GID` `0`), then `docker compose -f infra/compose/compose.yaml --profile sample --profile assistant config --images` piped to a check that no image is `latest`.
- `terraform`: `hashicorp/setup-terraform` (version from `infra/README.md` or the env's `required_version`), `terraform fmt -recursive -check infra/terraform`, then in `infra/terraform/envs/dev`: `terraform init -backend=false` and `terraform validate`. Never `plan` or `apply`; no cloud credentials.
- `artboards`: Python 3 (the runner's), `python -I docs/design/mockups/check_dc.py <folder>` for every module folder the mockups README names (a shell loop over the folders that contain `.dc.html` files, failing on the first non-zero exit).

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the branch pushed with the draft pull request open, when the latest CI run completes, then its jobs include `images (titration)`, `images (ingest)`, `images (web)`, `images (assistant)`, `images (mcp)`, `images (fhir-load)`, `compose`, `terraform`, `artboards`, all `success`, and the run as a whole is `success`.
2. Each `images (<name>)` log shows the health body (for the services) or the usage text (for fhir-load) after the build.
3. The `compose` log contains `config` and no `latest`.
4. The `terraform` log contains `Success! The configuration is valid.`
5. The `artboards` log shows at least one `check_dc.py` invocation per module folder and no error.
6. `grep -c "push: false" .github/workflows/ci.yml` prints `1`; the file contains no `docker/login-action` and no `ghcr.io`.

## Constraints

- No registry, no login, no secret (ADR 0023).
- Each job removes what it started (`if: always()`), as HIE's `image` job does.
- English comments that say why; the matrix keeps one line per image.

## Out of scope

- Pushing images anywhere; the release workflow (epic 04).
- Running the Compose stack in CI (`up`): it needs the Docker socket and the runtime images; `config` is the check, the stack is validated locally (epic 02).

## Definition of done

- Acceptance statements 1 to 6 hold on GitHub.
- The total wall time of the run is reported.
- No TODO, no commented-out step.
- Nothing committed; the report lists the files touched and the action versions pinned.

## Constraints added by /execute (2026-10-29)

- `docs/design/mockups/check_dc.py` assumes `<folder>/project/`, but the committed module folders (`admin`, `analysis`, `cds`, ...) hold their `*.dc.html` and `canvas.json` directly, and the script never exits non-zero. Fix the script, not the layout: when `<folder>/project/` does not exist, read `<folder>` itself (same checks, `canvas.json` beside the files); exit `1` whenever it prints a problem, `0` on `OK`. Update the `check_dc.py` line of `docs/design/mockups/README.md` to say both layouts work. No artboard content changes.
- The `artboards` job loops over every `docs/design/mockups/*/` folder that contains a `.dc.html` file and runs `python -I docs/design/mockups/check_dc.py <folder>`, failing on the first non-zero exit.
- `images`: reuse the action SHAs and the smoke checks of `.github/workflows/release.yml` so CI and release agree. `terraform`: pin a 1.9+ Terraform via `hashicorp/setup-terraform` (SHA-pinned), `fmt -recursive -check` at `infra/terraform` and `init -backend=false && validate` in `infra/terraform/envs/dev`. `compose`: set the five password variables and `DOCKER_GID` as dummy job env values before `docker compose config -q`.
