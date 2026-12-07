# Fresh data shape and every load through HIE

Slug: `loads-through-hie` · Created: 2026-11-25 · Branch: `feat/loads-through-hie` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/loads-through-hie`

## Request

Issue #439 (https://github.com/HeliosSoftware/titration/issues/439): "Data loaded through HIE stays invisible to the Assistant for up to 15 minutes; every load goes through HIE". The person, in the conversation: "we cannot load data and have to guess 15 minutes until the agent has visibility"; "I do not want things reserved for local; now that HIE exists the load should always go through it, in production and locally"; "in the deploy, load the S3 data directly through HIE, no longer directly to HFS"; "in the end there will be no views loaded, the agent must explore".

## Understanding

Today the Assistant can say an Organization has no data for up to 15 minutes after HIE delivered it, because titration answers a kept count of the data and a new HFS never looks empty (it ships its own definitions). After this, the next question after a delivery sees the data. Every load of hospital data, the development sample and the deploy's dataset alike, arrives through an HIE source that stays visible in Sources, and no stack is given prepared views: the Assistant makes the ones it needs.

## Scope

In:
- A kept data shape (list and per type) is read again once the engine received data after it; the views profile starts a background pass on the same signal.
- The ten FHIR conformance resource types are not listed, described or viewed as the Organization's data (closes #438).
- The local stack shows HIE a folder of the checkout; `fhir-load load` creates an HIE folder source for the Northgate sample and never writes to HFS.
- The deploy seed creates an HIE S3 source for the TPAD dataset, checks counts, and publishes no views; the deploy starts HIE before the seed.
- ADRs, RELEASING.md, READMEs and the testing matrix follow.

Out:
- Recounting when nobody asks, and a cap on recounts during a long load (decision 6).
- Deleting the 34 view definitions (decision 5).
- The analysis panel's "Data as of" time zone (seen 2026-11-25; a separate issue).
- How the Assistant chose to count "pending" (its judgement, not scripted).
- A release: the feature ends at its pull request.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | One pull request or two (the fix is small, the deploy change is risky)? | One pull request | The person's choice; the deploy part is proven on a local Compose stack against the real bucket before the pull request. If HIE cannot carry the full dataset, the whole pull request waits for a decision |
| 2 | How is the Northgate sample loaded locally? | One command: `fhir-load load` writes NDJSON to the folder HIE sees and creates the source through HIE's API | Repeatable, and automatic validations use the same path |
| 3 | Which resource types stop being listed as the Organization's data? | FHIR's conformance category: CapabilityStatement, StructureDefinition, ImplementationGuide, SearchParameter, MessageDefinition, OperationDefinition, CompartmentDefinition, StructureMap, GraphDefinition, ExampleScenario | Covers what HFS ships now and later; terminology (ValueSet, CodeSystem) stays because a hospital may load it |
| 4 | What becomes of the source the seed creates? | It stays as "TPAD synthetic data" with no expected arrival | The site shows where its data came from and Monitoring never calls it late |
| 5 | Are the 34 generic views still loaded anywhere? | No. No stack loads views; the definitions stay in `fhir-load` as test material only | "The agent must explore"; ends ADR 0037 point 8. Known risk, accepted: views the Assistant makes on the hosted dataset are not pre-checked; epic 03 measures one before the pull request |
| 6 | Is a recount capped while a long load runs? | Not for now; the count of every type is measured on the TPAD dataset in epic 03, and above 2 s it goes back to the person | No magic numbers without a measurement |
| 7 | When is a kept answer read again? | On the next request after the engine received data; never eagerly | The person: recalculating on every delivery is not the best idea |
| 8 | Is the 15 minute bound different locally? | No: one bound everywhere, used when the engine cannot be asked | Nothing reserved for local |

Givens from the repo: the "engine received" signal is the newest `last_received_at` of HIE's source list (a bulk hand-over is not stamped on the resources); HIE knows no Organization (ADR 0027); titration's integration tests publish their own fixture to a throwaway HFS, which is test setup and not a load. Verified 2026-11-25: HIE 0.3.0 lists the 24 objects of the TPAD v5 prefix anonymously in region `us-east-1`.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `services/titration` | Stale-on-delivery for the kept shapes and profile; the conformance types; integration tests' fixture | `.agents/skills/backend/SKILL.md`, `services/titration/README.md`, `Titration.Application/Analyses/GetDataShape/`, `GetResourceShape/`, `GetDataProfile/`, `Titration.Infrastructure/Hie/HieSourcesReader.cs` |
| `apphost` | The samples folder mounted into HIE | `.agents/skills/aspire-apphost/SKILL.md`, `apphost/apphost.cs`, `apphost/README.md` |
| `packages/fhir-load` | NDJSON, the HIE source, no HFS, no `views` command | `packages/fhir-load/README.md`, `src/cli.ts`, `src/load.ts` |
| `infra/compose`, `.github/workflows/release.yml` | The seed through HIE, no views, HIE before the seed | `infra/compose/README.md`, `infra/compose/seed/load.sh`, `RELEASING.md` |
| `docs` | ADR 0025, 0027, 0032, 0037, pending rows 152 and 153, the testing matrix and TPAD pages | `docs/decisions/README.md` |

## Contracts

No endpoint, tool or answer changes shape. `fhir-load`: `load [--hie <url>] [--folder <host folder>] [--path <folder as the engine sees it>]` replaces `load <path> --url --organization`; `views` is removed; `generate --out` writes NDJSON. Seed variables: the bucket, prefix and region of the dataset replace `SEED_FILES_URL`; `SEED_VIEWS_FILE` and `SEED_VIEWS_INDEX` go. HIE sources created: `northgate-sample` (local), `tpad-synthetic-data` (deploy).

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-fresh-shape` | After a delivery the next request sees the data; server definitions are not data | 3 |
| `02-local-loads` | One command loads the sample through HIE, no views, and the Assistant answers at once | 3 |
| `03-deploy-seed` | The seed loads TPAD through an HIE S3 source, no views, proven on Compose against the real bucket | 3 |

## Design gaps recorded

None. No page changes; "No views yet." (row 271) already covers a site without views.

## Pull request

Closes #439 and #438. The feature has no brief under `docs/modules/` and no row in ROADMAP.md: the committer does not do the roadmap step.

## Open questions

None. The briefing does not end with open questions.
