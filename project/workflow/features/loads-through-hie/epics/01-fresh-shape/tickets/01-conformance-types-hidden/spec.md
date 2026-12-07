# Ticket 01 · Conformance resource types are not the Organization's data

Feature: `loads-through-hie` · Epic: `01-fresh-shape` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/loads-through-hie/brief.md`
- `services/titration/README.md` (the long Analyses paragraph near line 34, "The views seam", "Home data line", the settings table)
- `services/titration/Titration.Application/Analyses/GetDataShape/DataShapeReader.cs`
- `services/titration/Titration.Application/Analyses/GetResourceShape/`
- `services/titration/Titration.Tests/Analyses/DataShapeTests.cs`, `ResourceShapeTests.cs`
- `docs/decisions/0037-views-made-by-the-assistant.md` (points 4 and 5)
- Issue #438

## Requirement

`GetDataShape` and `GetResourceShape` stop treating the resources that describe the FHIR server as the Organization's data. The ten resource types of FHIR's conformance category are never listed and never described: CapabilityStatement, StructureDefinition, ImplementationGuide, SearchParameter, MessageDefinition, OperationDefinition, CompartmentDefinition, StructureMap, GraphDefinition, ExampleScenario. They join ViewDefinition and Library, which are already left out. `CreateView` refuses a view over one of them the way it refuses a type with no data.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given an HFS that holds SearchParameter and CompartmentDefinition resources, when `GET /analyses/data/shape` is asked, then no item has one of the ten types, ViewDefinition or Library.
2. Given the same HFS, when `GET /analyses/data/shape/SearchParameter` is asked, then the answer is 404 with code `resource-type-not-found`, as for a type that holds no resource.
3. Given an Organization whose only resources are of those types, when the data shape is read, then `items` is empty and the shape is not kept (the next request reads the data source again).
4. Given a ViewDefinition whose `resource` is `SearchParameter`, when `POST /analyses/views` is asked, then the answer is 422 with a problem of code `no-data`.
5. ValueSet, CodeSystem, ConceptMap and NamingSystem are still listed when they hold resources.

## Constraints

- One list of the left-out types, used by the three use cases; no second copy.
- The contract of the three endpoints does not change (shapes, codes); `services/titration/openapi/titration.json` changes only if a description does.
- `services/titration/README.md` says which types are left out and why, where it describes the data shape (rule 13).
- `services/mcp/README.md` and the tool descriptions say nothing that this makes false.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Hiding terminology resources (briefing decision 3).
- Telling a resource the server shipped from one the Organization loaded.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
