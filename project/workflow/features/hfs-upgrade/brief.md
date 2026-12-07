# HFS 0.2.10: upgrade, adapt and lower the limits

Slug: `hfs-upgrade` · Created: 2026-11-25 · Branch: `feat/hfs-upgrade` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/hfs-upgrade` · Slot: 3 · Issue: #244

## Request

Create a new worktree, run an analyze for a feature that updates HFS, and see whether we must adapt anything new.

## Understanding

Titration runs the Helios FHIR Server (HFS) 0.2.8. HFS 0.2.10 makes the views a query reads much cheaper to build (HeliosSoftware/hfs#2576, #2586, #2587), so the product moves to it. Two things in Titration stop working if only the version number changes, and both are fixed here: the Compose stack checks HFS's health with a shell the new image no longer has, and a query that runs out of time now answers in a way Titration does not recognise. With the faster version in place, the four HFS limits that were raised to 300 seconds as a stopgap are measured again and lowered.

## Scope

In:
- Both stacks (Aspire and Compose), the S3 development fixture and the two integration tests run HFS 0.2.10, and `/health` says so.
- The Compose stack becomes healthy with an HFS image that has no shell, and everything that waited for a healthy HFS still does.
- A query HFS stops for running out of time ends as "Timed out after N s", as before, not as "Data is not available. Try again."
- The four raised HFS limits of the Compose stack are set from measurements on HFS 0.2.10, with the timeouts that depend on them; the measurements are written in the Compose README. This closes #244.

Out:
- The data profile and data shape kept in memory (`DataProfileKeeper`): issue #450, which this feature unblocks.
- New FHIRPath spellings in the generic views. The views keep the spellings they use; the integration tests prove them again on 0.2.10.
- The number of row counts that run at a time (`ViewCountsAtATime`) and MCP's limit for a call to titration (`Titration:TimeoutSeconds`): no evidence yet that they need to move; #450 looks at them.
- Any release. The feature ends at its pull request.
- Dated records of what ran on an older version: `docs/testing/TPAD_V5_CHARTS_AND_PROMPTS.md`, `docs/testing/TPAD_V6_CHARTS_AND_PROMPTS.md`, the HFS qualification documents under `docs/modules/05-sources/`, the shipped entry at `ROADMAP.md:205`, and the 2026-11-17 measurement paragraph of `infra/compose/README.md`.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Which HFS version | 0.2.10 now, not next week's release | The three `$sql-run` fixes are already in 0.2.10 (released 2026-11-23); a later version is then a one-line move |
| 2 | Lower the four raised limits here or later | Here: measure on the Compose stack with the seeded dataset and lower them | A hung query waits up to 5 minutes today; closes #244 |
| 3 | How Compose checks HFS's health without a shell (given, not asked) | Probed from outside the HFS container with an image the stack already uses; no new external image | The 0.2.10 image is distroless (hfs#2592); a new external image needs its registry visibility checked before a release |
| 4 | What the person reads when a query runs out of time (given) | The existing "Timed out after N s"; no new copy | Only the recognition of HFS's new answer changes |
| 5 | Rule for a time limit (given) | Back to HFS's default (30 s) when the slowest measured read takes at most 15 s; otherwise twice the slowest, rounded up to the next 10 s | A margin of two, and no number without a measurement behind it |
| 6 | Rule for the rows-per-view limit (given) | Back to HFS's default (1,000,000) only when no view has more than 500,000 rows; otherwise it stays at 2,000,000 and the README names the view | `provenance_targets` had 1,526,832 rows on TPAD v5 |
| 7 | Callers' timeouts (given) | Each caller of HFS waits a few seconds longer than HFS's own limit, so HFS's answer arrives | Existing principle of `infra/compose/README.md` |
| 8 | Aspire's HFS limits (given) | Stay at HFS's defaults | SQLite and sample data |

## What changed in HFS between 0.2.8 and 0.2.10 that matters here

Read from the HFS release notes and pull requests on 2026-11-25, not from running it:

- hfs#2592: the image is distroless. No shell, no `bash`; the entrypoint is `/app/server`; a container-level health check cannot run. `/data` is still owned by uid 1000.
- hfs#2586: a `$sql-run` that runs out of `HFS_SOF_SQLQUERY_TIMEOUT_SECS` answers `504` with OperationOutcome code `timeout` and the text "The SQL query exceeded the server's N-second time limit. …". 0.2.8 answered `422` with "query exceeded Ns timeout". On PostgreSQL the materialization of a view now runs under that same budget, not under `HFS_PG_STATEMENT_TIMEOUT_MS`.
- hfs#2576, #2587: only the columns a query names are read, each stored resource is unpacked once, and plain `WHERE` filters of a single-view query are pushed into the view.
- Checked and not affecting this stack's configuration: `$bulk-submit` hardening (hfs#2687, #2621, #2651, #2700, #2753; no trusted-provider list is set, so any origin is still accepted), PostgreSQL `sslmode` (hfs#2747; the stack's URL carries none), per-tenant output paths (hfs#2755; flat tenant ids keep their folder), `unknown table '…'` wording (unchanged).

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `apphost/` | The image tag and its README row; the S3 fixture's pin | `.agents/skills/aspire-apphost/SKILL.md`, `apphost/README.md` |
| `infra/compose/` | Image tag, health check, the four limits, the seed's per-request limit, the README | `infra/compose/README.md`, `docs/decisions/0023-ci-release-and-compose-stack.md`, `docs/decisions/0025-release-deploys-to-titration-heliossoftware.md` |
| `services/titration` | The HFS adapter's reading of HFS's answers; the two integration tests' pin; the README | `.agents/skills/backend/SKILL.md`, `services/titration/Titration.Infrastructure/Hfs/HfsCalls.cs` |
| `services/mcp` | The default wait for HFS; a test for the timeout sentence | `.agents/skills/backend/SKILL.md`, `services/mcp/README.md` |
| `packages/fhir-load` | Wording that says a spelling is proven on HFS 0.2.8 | `packages/fhir-load/README.md` |
| `.github/workflows/release.yml` | Only if the deploy's wait for HFS must name another service | `RELEASING.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-hfs-0-2-10-in-both-stacks` | Both stacks run HFS 0.2.10 and come up healthy | 2 |
| `02-a-query-out-of-time-says-so` | A query HFS stops for time ends as "Timed out after N s" | 1 |
| `03-limits-from-measurements` | The Compose stack's HFS limits come from measurements on 0.2.10 | 1 |

## Risks to state in the pull request

- If `release.yml` changes, its deploy job runs only on a tag: say so, and say what was run by hand instead.
- The HFS facts above come from reading HFS's notes; the integration tests and the Compose run of epic 03 are the proof.

## Design gaps recorded

None.

## Open questions

None. The briefing does not end with open questions.
