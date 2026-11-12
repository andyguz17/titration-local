# Ticket 01 · release.yml

Feature: `ci-release-compose` · Epic: `04-release-workflow` · Size: M · Depends on: `03-ci-workflow/03-ci-images-infra-artboards`

## Read first

- `AGENTS.md` (rules 5, 13, 19)
- `docs/decisions/0023-ci-release-and-compose-stack.md` (Release contents, naming, no registry)
- HIE's `release.yml` (`gh api repos/HeliosSoftware/hie/contents/.github/workflows/release.yml -q .content | base64 -d`): the `Version` step, the `Package` step with sha256, `softprops/action-gh-release` with `prerelease: contains(github.ref_name, '-')` and `generate_release_notes: true`; ignore its `docker` push and `deploy` jobs
- `.github/workflows/ci.yml` (the `images` matrix and the build steps to reuse verbatim)
- `infra/compose/compose.yaml` (the image names `titration/<service>:${TITRATION_VERSION}` the loaded images must match), `infra/compose/README.md` (the install-from-Release steps the assets must satisfy)

## Requirement

`.github/workflows/release.yml`, named `Release`, runs on `push` of tags `v*`, never cancels an in-progress run, `permissions: contents: write` only on the job that creates the Release, on `ubuntu-24.04`:

- Job `images` (matrix of the six images, same Dockerfiles, build args `VERSION=<version without the leading v>` and `REVISION=<sha>`): builds with buildx (`load: true`, GHA cache), tags `titration/<name>:<version>`, runs the same smoke step as CI, then `docker save titration/<name>:<version> | gzip > titration-<name>-<version>.tar.gz` and `sha256sum` into `titration-<name>-<version>.tar.gz.sha256`, and uploads both as an artifact.
- Job `bundle`: `tar -czf titration-compose-<version>.tar.gz -C infra compose` (so it extracts to a `compose/` folder with `compose.yaml`, `.env.example`, `README.md`, `postgres/`), plus its `.sha256`, uploaded as an artifact.
- Job `release` (`needs: [images, bundle]`): downloads every artifact and creates the GitHub Release for the tag with all fourteen files, `prerelease: ${{ contains(github.ref_name, '-') }}`, `generate_release_notes: true`, and a short body header that says how to install (three lines: download, `docker load -i` each image, follow `compose/README.md`).

`<version>` is `${GITHUB_REF_NAME#v}`. Asset names: `titration-<name>-<version>.tar.gz`, `titration-<name>-<version>.tar.gz.sha256`, `titration-compose-<version>.tar.gz`, `titration-compose-<version>.tar.gz.sha256`.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the tag `v0.0.1-rc.<n>` pushed on the branch's `HEAD`, when the Release run completes, then it is `success` and `gh release view v0.0.1-rc.<n> --json isPrerelease,assets` prints `"isPrerelease":true` and exactly fourteen assets with the names above.
2. Given `titration-web-<version>.tar.gz` and its `.sha256` downloaded, when `sha256sum -c` runs, then `OK`; when `docker load -i` runs, then `docker image ls` shows `titration/web:<version>` with the label `org.opencontainers.image.version` equal to `<version>`.
3. Given the bundle downloaded, when it is extracted, then `compose/compose.yaml`, `compose/.env.example`, `compose/README.md` and `compose/postgres/` exist.
4. The Release body contains generated notes (a "What's Changed" heading or at least one pull request link) and the three install lines.
5. `grep -c -E "login-action|ghcr.io|self-hosted|DOCKER_HOST|ssh" .github/workflows/release.yml` prints `0`.
6. A tag without `-` would not be marked pre-release: `grep -c "contains(github.ref_name, '-')" .github/workflows/release.yml` prints `1`.

## Constraints

- No registry push, no deploy, no secret beyond `GITHUB_TOKEN` (ADR 0023).
- The Release is created once per tag; re-running the workflow for the same tag must not fail on an existing Release (the action's default upload behaviour replaces assets; state what happens).
- English comments that say why; the file reads like HIE's.
- The trial tag is a pre-release and is deleted by the validation's teardown; no `v0.x` tag without `-rc` is ever pushed from a feature branch.

## Out of scope

- The release skill (ticket 02).
- Version bumps in `package.json` or `.csproj` files: the tag is the version; images carry it as a label and the web shows it through the `VERSION` build arg.
- Signing images or assets (a next step for the ADR, not this ticket).

## Definition of done

- Acceptance statements 1 to 6 hold on GitHub.
- The size of the largest asset and the total run time are reported.
- No TODO, no commented-out step.
- Nothing committed; the report lists the files touched and the action versions pinned.
