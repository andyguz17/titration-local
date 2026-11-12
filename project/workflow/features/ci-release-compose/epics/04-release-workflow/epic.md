# Epic 04 · Release workflow

Feature: `ci-release-compose` · Status: see `state.json`

## Goal

A person pushes an annotated tag `vX.Y.Z` and, without a registry, gets a GitHub Release that anyone can install: the six images saved as `tar.gz` files with sha256 checksums, a Compose bundle (`compose.yaml`, `.env.example`, `README.md`, the Postgres init), and release notes generated from the merged pull requests. A tag with a `-` (for example `v0.1.0-rc.1`) is marked pre-release. A `release` skill tells the team how to cut, verify and, if needed, undo a release.

## Why this is one testable unit

The entry point is `git push origin <tag>`; the output is the Releases page (or `gh release view`): the assets, their checksums, the pre-release flag and the notes. Installing from it is `docker load` and `docker compose up`, which the Compose README already covers. A scratch pre-release tag exercises the whole path and is deleted afterwards.

## Start

From the worktree, with the tickets of this epic committed on `feat/ci-release-compose` and pushed:

```sh
git tag -a v0.0.1-rc.1 -m "Release workflow trial"
git push origin v0.0.1-rc.1
gh run list --workflow release.yml --limit 1
```

Open: `gh run watch <id>` and then `gh release view v0.0.1-rc.1`. Ready when: the Release page lists the assets.

## Scenarios

### S1 · A tag makes an installable pre-release

- Given: the tag `v0.0.1-rc.1` pushed
- When: the Release run completes and `gh release view v0.0.1-rc.1 --json assets,isPrerelease,body` is read
- Then: `isPrerelease` is `true`; the assets are `titration-<svc>-0.0.1-rc.1.tar.gz` and `.sha256` for the six images, `titration-compose-0.0.1-rc.1.tar.gz` and its `.sha256` (fourteen files); the body has generated notes

### S2 · The checksum and the image match

- Given: the assets downloaded for `web` and the bundle
- When: `sha256sum -c` runs on each and `docker load -i titration-web-0.0.1-rc.1.tar.gz`
- Then: both checksums print `OK`; `docker image ls` shows `titration/web:0.0.1-rc.1`; the bundle extracts to `compose.yaml`, `.env.example`, `README.md` and `postgres/`

### S3 · A loaded image runs the stack

- Given: all six images loaded and the bundle extracted into an empty folder with a filled `.env` that sets `TITRATION_VERSION=0.0.1-rc.1`
- When: `docker compose up -d --wait` (no `build`)
- Then: the five core services are healthy and the web answers on the configured port

### S4 · The procedure is written for the team

- Given: `.agents/skills/release/SKILL.md`
- When: a person follows it to make `v0.0.1-rc.2`
- Then: every command they need is in the skill (tag, push, watch, verify, undo), it is under 150 lines, and it is listed in `.agents/skills/README.md` and the skills table of `AGENTS.md`

### S5 · Undo

- Given: the trial Release exists
- When: `gh release delete v0.0.1-rc.1 --cleanup-tag --yes`
- Then: the Release and the tag are gone; `git ls-remote --tags origin` no longer lists it

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-release-yml` | M | epic 03 ticket 03 | `release.yml`: images saved as `tar.gz` + sha256, the Compose bundle, the GitHub Release with notes |
| `02-release-skill` | S | 01 | `.agents/skills/release/SKILL.md` with the procedure, rows in the skills index and in `AGENTS.md` |
