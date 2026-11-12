# Ticket 04 · Images workflow and the build-image action

Feature: `ci-cleanup` · Epic: `01-ci-by-area` · Size: M · Depends on: `01-ci-by-area/01-web-workflow-and-setup-action`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 8, 13, 15)
- `docs/decisions/0023-ci-release-and-compose-stack.md` (one image per deployable, built and smoked on every change)
- `git show origin/main:.github/workflows/ci.yml` (the former `images` matrix job, lines 215-262, and the `compose` job, lines 265-291)
- `.github/workflows/release.yml` (its `images` job repeats the same build and smoke, lines 21-73, then packages)
- `.github/workflows/web.yml` (the workflow pattern)

## Requirement

1. A local composite action `.github/actions/build-image/action.yml` with inputs `name`, `dockerfile`, `tag`, `version`, `revision` and optional `port`. It sets up buildx, builds the image from the repo root with `push: false`, `load: true`, build args `VERSION` and `REVISION`, GitHub Actions cache scoped by `name`, tags it with `tag`; then smokes it exactly as `ci.yml` did: when `port` is given, run the container detached publishing `port`, `curl --fail --retry 20 --retry-delay 3 --retry-all-errors http://localhost:<port>/health`; when `port` is empty, `docker run --rm <tag> --help` must exit 0; finally the container is removed even when the smoke failed. Third-party actions inside it keep the SHA pins and version comments of `ci.yml`.
2. `.github/workflows/images.yml`, `name: Images`, same triggers, permissions, concurrency (`images-${{ github.ref }}`) and runner as `web.yml`:
   - `image`: the six-entry matrix (titration 5162, ingest 5163, web 80, assistant 3000, mcp 5160, fhir-load no port) with the same Dockerfile paths as before, job display name `image (<name>)`, `fail-fast: false`, checkout then `uses: ./.github/actions/build-image` with tag `titration/<name>:ci`, version `ci`, revision `${{ github.sha }}`; timeout 60.
   - `compose`: checkout, the dummy env values and `docker compose -f infra/compose/compose.yaml config -q`, plus the "no image is `latest`" check, as `ci.yml` had them; timeout 10.
   - `ci` (`needs: [image, compose]`, `if: always()`): the summary pattern.
   No `check` stage here: images are their own build.
3. `.github/workflows/release.yml`: the `images` job replaces its build and smoke steps with one `uses: ./.github/actions/build-image` step (tag `titration/<name>:<version>`, version from the tag, revision `${{ github.sha }}`); the version, package (`docker save`, gzip, sha256) and upload steps stay. Triggers, permissions, `bundle` and `release` jobs do not change.

## Acceptance

1. Given the branch is pushed, when the push finishes, then the pull request's checks list has `Images / ci`, and the Images run shows six `image (<name>)` jobs, `compose` and `ci`, all green.
2. Given `release.yml`, when it is read, then its `images` job has no `docker/build-push-action` step and no inline smoke; it uses `./.github/actions/build-image`.
3. Given `images.yml` and `release.yml`, when both are read, then the smoke exists in exactly one place: the action.
4. Given the `fhir-load` matrix entry, when its job runs, then the smoke is `--help` and passes; for the other five it is `/health`.
5. Every third-party action in the new files is SHA-pinned with a version comment.

## Constraints

- The action runs from the repo root; Dockerfiles reference paths from the root (today's behaviour).
- `release.yml` keeps `permissions: contents: read` at the top and `contents: write` only on its `release` job.
- Job names are fixed vocabulary: `image`, `compose`, `ci`.
- English only; no attribution trailers.

## Out of scope

- A registry, pushing images anywhere, or "build once, promote" (ADR 0023 defers it).
- Any Dockerfile change.
- Running `release.yml` (epic 03, after the merge).

## Definition of done

- `images.yml`, `release.yml` and `.github/actions/build-image/action.yml` parse as YAML.
- `git status --short` lists only those three paths.
- Nothing committed; the report lists the files touched.
