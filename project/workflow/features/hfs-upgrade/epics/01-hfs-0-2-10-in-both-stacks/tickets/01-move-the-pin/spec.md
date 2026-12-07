# Ticket 01 · Move the pin to HFS 0.2.10

Feature: `hfs-upgrade` · Epic: `01-hfs-0-2-10-in-both-stacks` · Size: S · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/hfs-upgrade/brief.md` (the section on what changed in HFS)
- `AGENTS.md` (rules 1, 2, 4, 13, 14, 20)
- `.agents/skills/aspire-apphost/SKILL.md`, `.agents/skills/backend/SKILL.md`
- `apphost/apphost.cs` lines 67-89 (the `hfs` container) and `apphost/README.md` line 29 (its row)
- `apphost/hie/s3_fixture.py` line 39 (`IMAGES['hfs']`)
- `services/titration/Titration.Tests/Hfs/HfsViewsIntegrationTests.cs` line 318 and `services/titration/Titration.Tests/Sources/Impact/HieEngineImpactIntegrationTests.cs` line 96
- `services/titration/README.md` lines 52 and 91
- `packages/fhir-load/README.md` line 48 and `packages/fhir-load/src/views.ts` lines 99-100

## Requirement

Everything outside `infra/compose/` that pins or states the HFS version moves from 0.2.8 to 0.2.10: the apphost's default image tag and its README row, the S3 development fixture, the two integration tests that start a real HFS container, the example health answer and the `docker run` line of the titration README, and the two places in `packages/fhir-load` that say a FHIRPath spelling is proven on HFS 0.2.8. The integration tests are the proof that the generic views and the adapter still behave on 0.2.10; they are run, and anything they show is fixed or reported, never skipped.

## Acceptance

1. Given the Aspire stack, when `GET /health` of titration is read, then `services.hfs` is `{"status":"ready","version":"0.2.10"}`.
2. Given the worktree, when the files listed under "Read first" are searched for `0.2.8`, then none of them holds it.
3. Given Docker and Node, when `HfsViewsIntegrationTests` and `HieEngineImpactIntegrationTests` run, then every test passes against `ghcr.io/heliossoftware/hfs:0.2.10`.
4. Given `apphost/hie/s3_fixture_test.py`, when it runs, then it passes.

## Constraints

- `infra/compose/compose.yaml` is not touched here; ticket 02 moves its tag together with its health check.
- The wording in `packages/fhir-load` changes only to name the version the tests now prove (0.2.10). No view gains or loses a FHIRPath spelling, and the `UNPROVEN_SPELLINGS` test is not relaxed.
- If an integration test fails on 0.2.10, the report says which one and with what answer from HFS. A failure that needs a design decision stops the ticket; it is not worked around by loosening the test.
- Dated records are left as they are: `docs/testing/TPAD_V5_CHARTS_AND_PROMPTS.md`, `docs/testing/TPAD_V6_CHARTS_AND_PROMPTS.md`, the HFS qualification documents under `docs/modules/05-sources/`, `ROADMAP.md` line 205, `docs/design/05-pending.md`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Compose stack (ticket 02), the reading of HFS's answers (epic 02), the limits (epic 03).
- Changing HIE's or the CDS Hooks server's version.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green, and so are `pnpm --filter @titration/fhir-load check` and `pnpm --filter @titration/fhir-load test`.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
