# Ticket 02 · Diagnose code: resources that do not exist, and the closest name

Feature: `code-editor-assist` · Epic: `06-problems-in-the-code` · Size: M · Depends on: `06-problems-in-the-code/01-diagnose-syntax-endpoint`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 15, 19)
- `.agents/skills/backend/SKILL.md` ("Before changing anything", "Shape of a service", ".NET")
- `docs/decisions/` the ADR "Code service" written by ticket `01-design-fold/01-code-service-adr`
- `/home/andres/Helios/titration/.claude/workflow/features/code-editor-assist/brief.md` (decisions 1-20)
- `services/titration/Titration.Application/Code/` (Diagnose use case)
- `services/titration/Titration.Application/Analyses/Runs/Execution/ComputeCode.cs` (extraction of `ctx.read` and `ctx.output` names), `ComputeInputs.cs` and `EarlierOutputs.cs` (what a block may read and the wording), `ChartBlockExecutor.cs`, `ChartSpecs.cs`, `ChartDataRules.cs` (chart references and wording)
- `services/titration/Titration.Infrastructure/Analyses/Runtime/analysis_program.py` (the `ctx` API)
- `services/titration/Titration.Application/Analyses/AnalysisDto.cs` (results and outputs of a block)

## Requirement

Extend "Diagnose code" with problems of kind `resource` when the request names an analysis and a block. What a block can reach is: the views of the Organization (light catalog), and the outputs of earlier blocks, taken from the latest ok result of each block at a lower position (the same rule a single-block run uses), with their kind and, for tables, their columns. SQL: the "no such table" and "no such column" problems of ticket 01 gain a `replacement`. Python (only with an analysis): add Ruff's undefined-name rules (F821, F822, F823) with `ctx` and `output` declared as built-ins, reported with Ruff's message; and check every literal name given to `ctx.read` and `ctx.output` using the extraction the run already has: `ctx.read("x")` where x is neither an earlier table output nor a view gives "x is not an output or a view"; where x is an earlier output that is not a table, "x is not a table; read it with ctx.output"; `ctx.output("x")` where x is not an earlier output gives "x is not an earlier output"; the span is the string literal. Chart JSON (only with an analysis, and only when the JSON parses): `data.datasetId` and each `references[].valueRef.datasetId` that is not an earlier table output gives `No dataset named "x"`; `x.field`, `x.idField`, `series[].field`, `partialField` and `valueRef.field` that are not columns of the named output, when that output's columns are known, give `No column named "f" in x`; the span is the string value. Schema validity stays with the run. Replacement: the candidate of the same kind (view, column of the views the statement names, earlier output, column of the dataset) with the smallest edit distance to the missing name, offered only when the distance is at most 2 and unique; it replaces the bare name (for `e.service_lime`, the part after the dot; for a string literal, the text inside the quotes). Without an analysis (Transforms, CDS Hooks) no resource problem and no undefined-name rule is reported.

## Acceptance

1. SQL naming a column one letter away from an existing column of a view it reads answers a problem with `replacement` equal to the existing column.
2. SQL naming a view that does not exist and is more than two edits from any view answers `no such table: <name>` without a replacement.
3. For a Compute block of an analysis that has run, `ctx.read("<earlier table output with one letter changed>")` answers "… is not an output or a view" with the earlier output as replacement, the span covering the string literal.
4. `ctx.output("nope")` answers "nope is not an earlier output".
5. An undefined Python name answers Ruff's "Undefined name" message; `ctx` and `output` are never reported.
6. For a Chart block, a `datasetId` that is not an earlier table output answers `No dataset named "…"`, and a `series[].field` that is not a column of the dataset answers `No column named "…" in …`.
7. The same Python sent without `analysisId` answers only syntax problems.

## Constraints

- Reuse the run's own extraction and wording; do not write a second parser for `ctx` calls.
- Outputs come from stored results only; nothing is run to diagnose.
- Organization scoping as everywhere; an analysis of another Organization answers the service's not-found.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency beyond the ones this spec names without stating it in the report.

## Out of scope

- Type checking, column checks inside Python (pandas expressions), schema validation of chart specs.
- Suggestions (epic 07).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (`pnpm --filter @titration/titration test`, or the workspace's own test script as its `package.json` names it).
- The service builds and its OpenAPI document regenerates; `pnpm --filter @titration/web check` is green when the contract changed.
- Structured logs with ids, no protected health information, no secrets; the code text is never logged.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
