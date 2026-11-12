# Epic 02 · The repo texts describe the new CI and the release flow

Feature: `ci-minutes` · Status: see `state.json`

## Goal

Every text in the repository that describes CI or releases tells the truth after epic 01: ADR 0023 carries a dated amendment, `AGENTS.md` names `ci.yml` and `release.yml`, `RELEASING.md` walks the whole flow (what a pull request runs, that a merge runs nothing, how to run CI by hand, the rehearsal with `verify`, the release, and which job names are the required checks of `main`), and the skills and `infra/README.md` no longer name `images.yml`, `Infra` or the five-workflow set.

## Why this is one testable unit

A person reads the documents and greps for the old names. No code runs.

## Start

Work in `/home/andres/Helios/titration/.claude/worktrees/ci-minutes`. No server is needed.

```sh
git status --short
```

Open: `RELEASING.md`, `docs/decisions/0023-ci-release-and-compose-stack.md`, `AGENTS.md`. Ready when: the files open.

## Scenarios

### S1 · No stale name anywhere

- Given: epic 01 is done.
- When: the person runs `grep -rn "images.yml\|services.yml\|web.yml\|packages.yml" --include=*.md --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=.claude . | grep -v "^./docs/decisions/"` from the worktree root.
- Then: it prints nothing. ADR history under `docs/decisions/` may still name the old files in dated lines.

### S2 · RELEASING.md walks the agreed flow

- Given: the person opens `RELEASING.md`.
- When: they read from the Overview to step 4.
- Then: they find, in this order, that a pull request runs `ci.yml` by area and builds images only when an image recipe or shared file changed; that a merge to `main` runs nothing and `gh workflow run ci.yml --ref main` (with `-f images=true` when images are wanted) is the manual way; that step 1 no longer asks to check runs on `main`; that step 2's rehearsal runs `verify` first, then images and bundle, publishes a pre-release and skips deploy; that step 3's release runs the same chain and deploys; and the job names that the owner sets as required checks of `main` (`changes`, `web`, `titration`, `ingest`, `mcp-assistant`, `packages`, `compose`, `image (titration)`, `image (ingest)`, `image (web)`, `image (assistant)`, `image (mcp)`), with the note that a skipped job counts as passing. The file ends with a dated line `2026-11-03:` about this change.

### S3 · ADR 0023 is amended and indexed

- Given: the person opens `docs/decisions/0023-ci-release-and-compose-stack.md` and `docs/decisions/README.md`.
- When: they look for the 2026-11-03 amendment.
- Then: the ADR has a section `## Amendment (2026-11-03): one workflow by area, nothing on main, verified releases` (title may vary after the date) stating decisions 1 to 5 of the request; its `**Status:**` line includes `amended 2026-11-03`; the README row of 0023 includes `2026-11-03`; the README ends with a dated line `2026-11-03: ADR 0023 amended: ...`.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-repo-texts` | M | `01-ci-by-area/01-ci-workflow` | ADR 0023 amendment + status + index; `AGENTS.md` row; `RELEASING.md` flow; skills `pre-push`, `release`, `repo-hygiene`; `infra/README.md` |
