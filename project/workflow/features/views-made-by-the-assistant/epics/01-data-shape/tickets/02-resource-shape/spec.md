# Ticket 02 · Filled elements and frequent coded values of a resource type

Feature: `views-made-by-the-assistant` · Epic: `01-data-shape` · Size: M · Depends on: `01-data-shape/01-resource-counts`

## Read first

- `AGENTS.md` (rules 2, 9, 11, 12, 13, 20)
- `docs/decisions/0037-views-made-by-the-assistant.md` (the decision this feature builds)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0014-titration-service.md`, point 7 (what the model sees)
- The code of ticket `01-resource-counts` (same folder, same adapter)
- `services/titration/Titration.Application/Analyses/AnalysesOptions.cs`

## Requirement

Query `GetResourceShape`: `GET /analyses/data/shape/{resourceType}` answers, over a sample of the most recently updated resources of that type, which elements are filled and how often, and the most frequent values of its coded elements. With it the Assistant knows which columns a view can have and which codes the data uses, without seeing a resource.

## Acceptance

1. Given HFS holds resources of the type, then 200 with `{ resourceType, count, sampled, elements, codedValues }`: `count` is the total of the type, `sampled` how many resources were read (at most `Analyses:ShapeSampleSize`, default 200).
2. `elements` has one `{ path, filled }` per element path that at least one sampled resource holds, down to primitive values, dotted, arrays without indexes (`category.coding.code`, `subject.reference`, `valueQuantity.value`); `filled` is how many sampled resources hold it; ordered by `path`.
3. `codedValues` has one `{ path, values }` per element that is a Coding (an object with `system` and `code`), `path` being the Coding's path (`category.coding`); `values` are the most frequent `{ system, code, display, count }` among the sampled resources, most frequent first, at most `Analyses:ShapeValuesPerElement` (default 20).
4. No value of any other element is in the answer: no name, identifier value, reference, date, quantity, free text or narrative. Only paths, numbers, and the system, code and display of Codings.
5. A type that holds no resource, or a name that is not a resource type, answers 404 with the code `resource-type-not-found`.
6. The two options are validated at start-up like the other `Analyses` options, and the OpenAPI document lists `GetResourceShape`.

## Constraints

- Only titration reads the resources; nothing read from them is logged, at any level.
- The sample is the most recently updated resources of the type; say so in the README sentence the last ticket writes, not in the answer.
- `text.div`, `contained` and extensions' values are never walked for values; an extension contributes its path only (`extension.url` is not a value to list).
- The kept answer follows the same keeping as ticket 01 (per Organization and type, `Analyses:DataProfileMinutes`).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Date ranges or numeric extremes (they wait for the disclosure policy, see the flag `profile_date_ranges`).
- A disclosure threshold on counts (ADR 0014 point 7 is still owed; recorded in ADR 0037).
- Suggesting a ViewDefinition.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with the Organization id and the ids of the flow; no protected health information, no value read from a resource, no secrets.
- Nothing committed; the report lists the files touched.
