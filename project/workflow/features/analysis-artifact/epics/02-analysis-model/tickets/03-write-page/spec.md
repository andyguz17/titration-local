# Ticket 03 · Write the page

Feature: `analysis-artifact` · Epic: `02-analysis-model` · Size: M · Depends on: `02-analysis-model/01-page-analysis-model`, `01-page-frame/03-page-scope`

## Read first

- `docs/modules/02-analysis/analysis-artifact/brief.md` (the feature)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (the contracts of this ticket come from it)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `services/titration/README.md`
- `docs/decisions/0031-code-service.md`
- `services/titration/Titration.Infrastructure/CodeTools/` (README, `pyproject.toml`, `CodeToolsOptions.cs`, `CodeToolsProbe.cs`, `ProcessCodeTools.cs`), `Titration.Application/Code/ICodeTools.cs`
- Where a pinned tool is provisioned: `services/titration/Dockerfile` (stage `code-tools`), `apphost/apphost.cs` and `apphost/README.md`, `services/titration/prepare_runtime_tests.py`, `.github/actions/setup/action.yml`, `.github/workflows/ci.yml` (image path filter), `.gitignore`, `Titration.Tests/Code/CodeToolsEnvironment.cs`
- `packages/ui/schemas/page-scope.v1.json` and how `chart-catalog.v1.json` is embedded in `Titration.Application.csproj` and copied in the Dockerfiles of `services/titration` and `services/mcp`

## Requirement

Use case: **WritePage**.

`PUT /analyses/{id}/page` with `{ source }` stores the page of a page analysis and answers 200 with the source as stored (formatted) and the analysis' new `revision`.

The code tools gain one pinned standalone binary, Biome (an exact version and a checksum), provisioned everywhere Ruff is: the image, Aspire, the tests and CI. The service checks its presence at start with the others. With it the door:

1. Parses the source as JSX. It must have a default export.
2. Checks every import against `page-scope.v1.json`, embedded in the service as the chart catalog is: only its modules, and only names they export.
3. Refuses the syntax ADR 0035 point 5 forbids, with one rule file for the binary: `while`, `do…while`, every `for`, generator functions, `async`, `await`, `Promise`, `queueMicrotask`, `setInterval`, labelled jumps.
4. Formats the source.

A page that fails any check answers 422 `page_rejected` with `problems` (`line`, `column`, `message`), and nothing is stored. Messages a person and the Assistant can act on: "X is not something a page can import." · "Loops are not written by hand in a page; use map, filter or reduce on the rows." · "A page does not wait by itself; its data comes from useCalculation." · "The page needs a default export."

A source over the code tools' size limit answers 413. A block analysis answers 409 `analysis_is_a_block_analysis`. When the binary is missing the answer is 503 with the code service's wording for an unavailable tool.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a page analysis, when a page that imports `AnalysisPage` and `Stat` from `@helios/ui/page` and exports a default function is written, then the answer is 200 with the formatted source and `revision` one more; `GET /analyses/{id}` returns that source.
2. Given a page with a syntax error on line 4, then 422 `page_rejected` with a problem on line 4 and the earlier page still stored.
3. Given `import _ from "lodash"`, then 422 with "lodash is not something a page can import."; given `import { Nope } from "@helios/ui/page"`, then 422 naming `Nope`.
4. Given a page containing a `while`, a `for…of`, a `do…while` or a generator function, then 422 with the message about loops; given `async`, `await`, `new Promise` or `setInterval`, then 422 with the message about waiting.
5. Given a page that uses `rows.map`, `filter`, `reduce`, `useState` and `useEffect`, then it is accepted.
6. Given a page with no default export, then 422 with "The page needs a default export."
7. Given the same source written twice, then the second answer returns identical text (formatting is stable).
8. The service's start fails with a clear message when the binary is absent, as it does for Ruff.

## Constraints

- The door checks and formats; it does not compile and does not rewrite the page (ADR 0035 point 5).
- Safety is the frame's; this is a check of authoring. Do not present it as a security boundary in a comment or a message.
- The binary is pinned to an exact version with a checksum in every place it is fetched; list every file touched in the report.
- `page-scope.v1.json` is read from `packages/ui/schemas`, never copied by hand; the image builds of `services/titration` and `services/mcp` must still find it.
- The rule file is the single list of forbidden syntax in the service; a test guards each entry (a rule from an ADR, AGENTS.md rule 20).
- ADR 0031 gains a dated line for the new tool, in the same change.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Compiling or rendering the page (`01-page-frame/01-artifact-frame`).
- Formatting JSX in the earlier code editor or its endpoints.
- A loop guard injected into the code: decided against.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
