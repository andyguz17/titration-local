# Ticket 03 · The sample is spread across the sources that loaded the type

Feature: `hfs-native-sql-run` · Epic: `03-resource-shape` · Size: M · Depends on: `03-resource-shape/02-shape-kinds-values-ranges`

## Read first

- `AGENTS.md` (rules 1, 2, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/brief.md`
- `docs/decisions/0036-ingestion-monitoring-from-the-engine.md` and `apphost/hie/hie.yaml:10`: HIE tags every resource it delivers with its source (`meta.tag`, system `urn:helios:hie:source`, code the source id)
- `services/titration/Titration.Infrastructure/Hfs/HfsFhirTypeReads.cs` (`SourceTagSystem`, `CountTagged`: `{Type}?_tag=urn:helios:hie:source|{id}&_summary=count`)
- `services/titration/Titration.Application/Sources/ImpactOfSource/ImpactOfSource.cs:169` (how the Organization's sources are listed through `IHieSources`)
- `services/titration/Titration.Application/Analyses/GetResourceShape/ResourceShapeReader.cs:18-47`, `services/titration/Titration.Application/Analyses/Data/IAnalysisDataSource.cs:45` (`SampleResources`), `services/titration/Titration.Infrastructure/Hfs/HfsAnalysisDataSource.cs:176` (`{Type}?_sort=-_lastUpdated&_count=N`: the newest N whatever their source)
- `services/titration/Titration.Application/Analyses/GetResourceShape/ResourceShapeKeeper.cs` (the shape is kept for `Analyses:DataProfileMinutes`, so the extra reads happen once per type and period)
- Tests: `services/titration/Titration.Tests/Analyses/ResourceShapeTests.cs`, `InMemoryDataSource.cs:164-170`, `services/titration/Titration.Tests/Hfs/HfsAnalysisDataSourceTests.cs:210`, `HfsViewsIntegrationTests.cs:207-240` (resources with a source tag)

## Requirement

The sample behind a resource shape is still at most `Analyses:ShapeSampleSize` resources (200), but it no longer is "the newest 200": one recent load from one source would hide how the other sources write the same resource type.

1. The sources of the Organization that hold resources of the type are found (the Organization's sources, and for each the count of resources of the type that carry its tag).
2. The sample size is shared equally among those sources, plus one more share when the type also holds resources that carry no source tag (the tagged counts add up to less than the type's count). Each source contributes its newest resources up to its share; a source with fewer resources than its share gives all of them.
3. What is left of the sample size is filled with the newest resources of the type whatever their source, without repeating a resource already taken.
4. With no source holding the type, or when the sources cannot be listed (HIE unreachable), the sample is the newest resources of the type, as today. The shape never fails because of the sources.

`sampled` is the number of resources actually read. The rest of the shape is built from the sample as ticket 02 defines.

## Acceptance

1. Given a type with 250 newer resources of one source or of none, and one older resource of another source that alone fills some element, the shape lists that element with `filled` 1.
2. Given a type none of whose resources carries a source tag, the shape answers as before: `sampled` is the smaller of the type's count and 200.
3. Given the sources cannot be listed, the shape still answers, from the newest resources.
4. A resource is never counted twice: `sampled` is never above the type's count.
5. The reads of HFS for one shape are bounded: one count per source and one page per contributing source, plus the fill.

## Constraints

- The port (`IAnalysisDataSource`) gains what it needs to read a sample by source; the application decides the shares, the adapter only reads (rule 11).
- No source name, id or count is added to the answer of the shape: the contract does not change in this ticket.
- Log one line per shape with the Organization id, the type, the number of sources that contributed and `sampled`; nothing read from a resource.
- `services/titration/README.md` ("The views seam" or where the shape is described) says how the sample is chosen.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A random sample, a sample by date ranges, a larger sample.
- Showing in the shape which source writes which element.
- The data shape and the data profile.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
