# Ticket 02 · The shape answers kinds, reference targets, code values, ranges and extensions

Feature: `hfs-native-sql-run` · Epic: `03-resource-shape` · Size: M · Depends on: `03-resource-shape/01-fhir-element-definitions`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`, `.agents/skills/design-brief/SKILL.md` (for the ADR amendment)
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/brief.md` (decisions 5 and 6)
- `docs/decisions/0037-views-made-by-the-assistant.md` point 5 ("No resource, name, identifier or free text reaches the model"), `docs/decisions/0014-titration-service.md` point 7
- `services/titration/Titration.Application/Analyses/GetResourceShape/`: `ResourceShapeBuilder.cs` (walks any JSON; skips `contained`, `extension`, `modifierExtension` and `text.div`; keeps values of Codings only), `ResourceShapeDto.cs`, `ResourceShapeReader.cs`, `ResourceShapeKeeper.cs`
- The lookup of ticket 01 (FHIR R4 kind of an element path)
- `services/titration/Titration.Application/Analyses/AnalysesOptions.cs` (`ShapeSampleSize`, `ShapeValuesPerElement`)
- `services/titration/Titration.Application/Analyses/GetDataProfile/DataProfiler.cs:132-146` (how a full day is told from a partial date for `from` and `to`; follow the same rule)
- Endpoint `GET /analyses/data/shape/{resourceType}` (`services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs:105,797`), `services/titration/openapi/titration.json`, the tool `titration_get_resource_shape` (`services/mcp/Titration/ViewTools.cs:54-72`), the generated clients of `services/mcp` and `apps/web`
- Tests: `services/titration/Titration.Tests/Analyses/ResourceShapeTests.cs`, `services/mcp/Titration.Mcp.Tests/ViewToolTests.cs:37,189,203`

## Requirement

The shape of a resource type keeps what it answers today (`count`, `sampled`, `elements` with `path` and `filled`, `codedValues`) and each element gains:

| Field | When | Content |
|---|---|---|
| `kind` | always | `code`, `text`, `number`, `boolean`, `date`, `reference` or `other`. From FHIR's definition of the element (ticket 01); when the definition does not know the element, from the JSON value: a string is `text`, a number `number`, a boolean `boolean`. |
| `values` | `kind` is `code` by FHIR's definition | A list of `{ "value": "<code>", "count": <n> }`: the values found in the sample with how many sampled resources hold each, most frequent first, at most `ShapeValuesPerElement`. Never for an element whose kind came from the JSON value. |
| `from`, `to` | `kind` is `date` | The first and last full day (`yyyy-MM-dd`) found; a partial date (a year, a year and month) is left out, as in the data profile. Absent when no full day was found. |
| `min`, `max` | `kind` is `number` | The lowest and highest value found. |
| `targets` | `kind` is `reference` | The resource types the sampled references point to, read from the text before the `/` of a relative reference, most frequent first. The element is the reference itself (`subject`), listed in addition to its children (`subject.reference`). |

Extensions are walked instead of skipped. An extension contributes paths written with its url, `extension[<url>]`, and its value and nested extensions below it (`extension[<url>].valueCode`, `extension[<url>].extension[<inner url>].valueString`); `modifierExtension` likewise. A value inside an extension follows the same rules as any element (a `valueCode` lists its values, a `valueString` does not, a `valueCoding` is counted in `codedValues`). `contained` and `text.div` stay as they are: their own path and nothing below.

When the FHIR server does not report FHIR 4.0 (its `metadata` `fhirVersion`), no definition is used: kinds come from the JSON value and no element has `values`.

The tool `titration_get_resource_shape` carries the new fields through and its description says, in one sentence, what an element now tells. ADR 0037 point 5 gets a dated amendment in place that lists what the shape answers now and repeats what never reaches the model.

## Acceptance

1. `Observation`: `status` has `kind` `code` and `values` whose counts add up to its `filled`; `subject` has `kind` `reference` and `targets` that name `Patient`; the element holding the observation's date-time has `kind` `date` with `from` not after `to`; a numeric value element has `kind` `number` with `min` not above `max`.
2. `Patient`: `gender` has `kind` `code` with `values`; `name.family` has `kind` `text` and no `values`; `birthDate` has `kind` `date` with `from` and `to`; no family name, given name, identifier value or address line of any sampled patient is in the answer.
3. A resource with an extension holding a code and one holding a free text: both urls appear as `extension[<url>]` paths; the code's values are listed; the free text is not in the answer.
4. `count`, `sampled`, `filled` and `codedValues` answer what they answered before for the same data.
5. The OpenAPI document carries the new fields; the clients of `services/mcp` and `apps/web` are regenerated; the tool answers the fields.
6. ADR 0037 point 5 carries the dated amendment; nothing of it was removed.

## Constraints

- Structure only (ADR 0037 point 5): the only values in the answer are codes of elements FHIR declares as `code`, Codings, the first and last day of dates, and the lowest and highest of numbers. No string of kind `text`, no identifier, no reference id, no narrative.
- No list of resource types, of elements or of extension urls in the code: everything comes from the sampled JSON and from ticket 01's definitions.
- Nothing read from a resource is logged (rule 12).
- The size of the answer stays bounded: `values` and `codedValues` by `ShapeValuesPerElement`; paths come from at most `ShapeSampleSize` resources.
- New fields are optional in the contract and absent when they do not apply (no nulls, as the existing DTOs do).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- How the sample is chosen (ticket 03).
- The disclosure check of ADR 0014 point 7 (issue #461).
- The data shape (`/analyses/data/shape`), the data profile, any page.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check`, `pnpm --filter @titration/titration test`, `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green; `pnpm --filter @titration/web check` is green after the types are regenerated.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
