# Ticket 01 · HFS 0.2.8 everywhere it is pinned

Feature: `hfs-upgrade-and-view-failures` · Epic: `01-hfs-upgrade` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 2, 4, 13, 14, 15)
- `.agents/skills/aspire-apphost/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-upgrade-and-view-failures/brief.md` (Scope, the probe table)
- `infra/compose/compose.yaml` (the `hfs` service, lines 47-56), `apphost/apphost.cs` (the `hfs` container, `Hfs:ImageTag`)
- `services/titration/Titration.Tests/Hfs/HfsViewsIntegrationTests.cs` (`LoadedHfs.Image`)
- `apphost/README.md` (resource table), `services/titration/README.md` (sample health JSON and the standalone `docker run`)

## Requirement

The HFS version the stack runs is 0.2.8 in every place that pins it, and the documents that name the pinned version say 0.2.8.

## Acceptance

1. `infra/compose/compose.yaml` runs `ghcr.io/heliossoftware/hfs:0.2.8`.
2. `apphost/apphost.cs` defaults `Hfs:ImageTag` to `0.2.8`.
3. The HFS integration tests of the titration service start `ghcr.io/heliossoftware/hfs:0.2.8` and pass.
4. `apphost/README.md` and `services/titration/README.md` name 0.2.8 where they named the pinned 0.2.5 (the resource table, the sample health JSON, the standalone `docker run`).
5. On the running stack, the titration health answer shows HFS `ready` with version `0.2.8`.

## Constraints

- The Compose file and the apphost are bumped together (the comment above the image line says so).
- Leave unchanged: the `HFS_BULK_SUBMIT_OUTPUT_DIR` comment in `compose.yaml` (an observation on 0.2.5, not re-tested), `packages/fhir-load/README.md` ("HFS 0.2.5 or newer is required" stays true), the fake `"0.2.5"` strings in `Titration.Tests/Health/`, and `docs/modules/05-sources/new-source-s3/brief.md` (dated research notes).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The send-out expression (ticket 02), the seed (ticket 03), `ROADMAP.md` (the pull request step moves the line).
- Any other image version.

## Definition of done

- `pnpm --filter @titration/titration test` is green, including the HFS integration tests on 0.2.8.
- `grep -rn "hfs:0.2.5\|\"0.2.5\"" infra/compose apphost` returns only the unchanged `HFS_BULK_SUBMIT_OUTPUT_DIR` comment line, if anything.
- No dead code, no commented-out code, no TODOs.
- Nothing committed; the report lists the files touched.
