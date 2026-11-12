# Epic 03 · First release

Feature: `ci-cleanup` · Status: see `state.json`

## Goal

`RELEASING.md` tells the team to rehearse before publishing a version: a throwaway pre-release tag from `main`, the fourteen assets checked, the install smoke on a Docker host, then the fixed tag and the rehearsal deleted. After this feature is merged, the team runs that procedure once and Titration `v0.1.0` exists as a GitHub Release.

## Why this is one testable unit

The entry point is the Releases page of the repository and the Docker host where the Release is installed. No code is read; the person follows `RELEASING.md` and looks at what GitHub and Docker show.

## Start

Only after the pull request is merged. From an up-to-date `main` checkout (`/home/andres/Helios/titration`):

```sh
git switch main && git pull --ff-only
gh run list --branch main --limit 10 --json name,conclusion,headSha
```

Ready when: the five runs for the `main` head commit (Web, Services, Packages, Images, Infra) all show `success`.

## Scenarios

### S1 · Rehearsal release

- Given: `main` green as above, Docker Desktop running
- When: you follow the "Rehearsal" step of `RELEASING.md` with tag `v0.0.0-rehearsal.<YYYYMMDDHHMM>`
- Then: the release run finishes green; `gh release view <tag>` lists fourteen assets (six `titration-<name>-<version>.tar.gz`, `titration-compose-<version>.tar.gz`, and a `.sha256` for each) and the Release is marked pre-release

### S2 · Install from the rehearsal Release

- Given: the rehearsal Release
- When: you follow "Install from a GitHub Release" in `infra/compose/README.md` on Docker Desktop
- Then: `sha256sum -c` passes for every file, `docker compose ps` shows every service healthy and `http://localhost` answers with the web

### S3 · The fixed version

- Given: S1 and S2 passed
- When: you tag `v0.1.0` as `RELEASING.md` says, wait for the run, and delete the rehearsal Release with its tag
- Then: `gh release list` shows `v0.1.0` (not a pre-release, fourteen assets, generated notes listing the merged pull requests) and no rehearsal Release; `git ls-remote --tags origin` shows no rehearsal tag

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-releasing-rehearsal-step` | S | `01-ci-by-area/05-infra-workflow-and-docs` | `RELEASING.md`: precondition on the five runs, the rehearsal step, the release skill's "stop on red" line |
