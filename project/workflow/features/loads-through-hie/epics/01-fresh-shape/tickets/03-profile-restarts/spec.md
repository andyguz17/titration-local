# Ticket 03 · The views profile is profiled again when HIE delivers

Feature: `loads-through-hie` · Epic: `01-fresh-shape` · Size: S · Depends on: `01-fresh-shape/02-stale-on-delivery`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/loads-through-hie/brief.md`
- `services/titration/README.md` (the long Analyses paragraph near line 34, "The views seam", "Home data line", the settings table)
- `services/titration/Titration.Application/Analyses/GetDataProfile/DataProfileKeeper.cs` (answers the kept profile and works again in the background past the minutes; `Start`, `Add`)
- `services/titration/Titration.Tests/Analyses/DataProfileTests.cs`
- The port ticket 02 added for the engine's newest receipt

## Requirement

`GetDataProfile` treats a kept profile as old when the engine has received data after it was profiled (`ProfiledAt`), exactly as it treats one older than `Analyses:DataProfileMinutes`: the kept profile is answered at once and a new pass starts in the background. A request never waits for the pass and never fails because of the engine.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a kept profile and an engine receipt later than `ProfiledAt`, when the profile is asked, then the kept profile is answered and one background pass starts; when it ends, the next request answers the new profile.
2. Given a pass already running, when more requests arrive, then no second pass starts.
3. Given the engine unreachable or with no receipt, then the profile behaves as today.
4. On the running stack: a view over a resource type, more resources of that type delivered through HIE, then the profile shows the new row count within 90 seconds, without a restart.

## Constraints

- Same engine port as ticket 02; no second way to ask the engine.
- A view saved during a pass is still kept (fix e8f28b81 on main); do not regress `DataProfileTests` "view saved during a pass".
- `services/titration/README.md` says the second reason a profile is profiled again.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Making a request wait for a fresh profile.
- Changing what a profile holds.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
