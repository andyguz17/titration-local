# Ticket 02 · A kept data shape goes stale when HIE delivers

Feature: `loads-through-hie` · Epic: `01-fresh-shape` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/loads-through-hie/brief.md`
- `services/titration/README.md` (the long Analyses paragraph near line 34, "The views seam", "Home data line", the settings table)
- `services/titration/Titration.Application/Analyses/GetDataShape/DataShapeKeeper.cs`, `GetResourceShape/ResourceShapeKeeper.cs`
- `services/titration/Titration.Application/Home/ISourcesReader.cs`, `services/titration/Titration.Infrastructure/Hie/HieSourcesReader.cs` (reads `GET api/sources`, `last_received_at`)
- `services/titration/Titration.Tests/Analyses/DataShapeTests.cs`, `ResourceShapeTests.cs`, `services/titration/Titration.Tests/Hie/StubHie.cs`
- Issue #439

## Requirement

The data shape and the shape of a resource type that titration keeps for `Analyses:DataProfileMinutes` are read again as soon as the engine (HIE) has received data after they were read. Each request for a kept shape first asks the engine when a source last received data (the newest `last_received_at` of its source list); a kept shape read before that instant is stale and is read again in the same request. Nothing is read again when nobody asks. When the engine cannot be reached, has no source, or no source has received anything, the kept shape is answered as today and expires by the minutes alone; the request never fails because of the engine. `ResourceShapeKeeper` also stops keeping a not-found answer.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a kept data shape and an engine whose newest receipt is older than the read, when the shape is asked again, then the kept answer is given and the data source is not read.
2. Given a kept data shape and an engine whose newest receipt is later than the read, when the shape is asked, then the data source is read again and the new counts are answered; the same holds for the shape of a resource type.
3. Given the engine unreachable, answering an error, listing no source, or listing only sources that never received, when a kept shape is asked, then the kept answer is given until the minutes pass.
4. Given a resource type with no resource, when its shape is asked twice and resources arrive in between, then the second request answers them (a not-found is never kept).
5. On the running stack: a shape read, then a delivery through an HIE source, then the next shape request shows the delivered resources, with no wait.

## Constraints

- The engine is asked through an Application port; the HTTP call stays in Infrastructure (rule 11). Reuse the engine's source list read; do not add a second HTTP client for the same endpoint. `ISourcesReader.Describe` throws when no source has received and builds text for Home: do not make shape reads depend on that behaviour.
- One engine call per shape request at most, with a short timeout that falls back to the kept answer; log the fallback once per request with the Organization id, no body.
- HIE knows no Organization (ADR 0027 point 4): the engine's receipt counts for the stack's Organization.
- `Analyses:DataProfileMinutes` keeps its meaning and default as the upper bound, the same in every environment; no new setting unless the report justifies it.
- `services/titration/README.md`: the Analyses paragraph and "The views seam" ("Nothing is cached, with two exceptions" leaves the shape keepers out today) say what is kept and what makes it stale.
- No change to the answers' shape; the Assistant's tools and guidance need no change.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Recounting when the engine delivers and nobody asks (briefing: read on the next request only).
- A cap on recounts during a long load (decided after it is measured on the hosted dataset; brief, decision 6).
- The views profile (ticket 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
