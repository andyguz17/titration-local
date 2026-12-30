## What changes

- **ci**: the action that builds an image takes BuildKit and the Docker Hub base images (`node`, `caddy`) from Google's public mirror, `mirror.gcr.io`. BuildKit falls back to Docker Hub for what the mirror does not have.

## In plain words

The release of v0.2.7 failed although nothing was wrong in it: GitHub's machines could not sign in to Docker Hub, so none of the five images was built. A release no longer depends on that sign-in.

## Architecture decisions

None.

## Side effects checked

- The action is used by `ci.yml` (`image (...)`) and by `release.yml` (`images (...)`); both change alike.
- The images are the same: the mirror serves the same digests. Images of other registries (`ghcr.io`, `mcr.microsoft.com`) are not touched.
- The tests that start a PostgreSQL container still pull from Docker Hub as before.

## How to verify

- The five `image (...)` jobs of this pull request build and start each image through the mirror.

**Tested by hand**

A builder made with the same two settings built a stage from `node:26.3.0-bookworm-slim`.

## Links

- Failed run: https://github.com/HeliosSoftware/titration/actions/runs/49894075023
- [x] `ROADMAP.md`: N/A
