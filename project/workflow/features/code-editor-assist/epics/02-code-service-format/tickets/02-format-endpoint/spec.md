# Ticket 02 · Format code: the use case and its endpoint

Feature: `code-editor-assist` · Epic: `02-code-service-format` · Size: M · Depends on: `02-code-service-format/01-code-tools-environment`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 15, 19)
- `.agents/skills/backend/SKILL.md` ("Before changing anything", "Shape of a service", ".NET")
- `docs/decisions/` the ADR "Code service" written by ticket `01-design-fold/01-code-service-adr`
- `/home/andres/Helios/titration/.claude/workflow/features/code-editor-assist/brief.md` (decisions 1-20)
- `services/titration/Titration.Application/Code/` (the `ICodeTools` port of ticket 01)
- `services/titration/Titration.Application/Analyses/MoveBlock/` and `GetViewProfile/` (shape of a small use case), `Titration.Application/ApplicationServiceCollectionExtensions.cs` (explicit handler registration)
- `services/titration/Titration.Api/Program.cs` and `Titration.Api/Analyses/AnalysesEndpoints.cs` (endpoint registration, `.WithName`, `.Produces<ErrorDto>`, request records)
- `services/titration/Titration.Tests/Analyses/TryBlockEndpointTests.cs` and `AnalysesOpenApiTests.cs`
- `services/titration/Titration.Domain/Analyses/BlockType.cs` (`BlockLanguage`)
- `services/titration/Titration.Application/Analyses/Runs/Execution/SqlBlockExecutor.cs` (the `-- output: name` first line)
- `services/titration/README.md`

## Requirement

Add the use case "Format code" and its endpoint `POST /code/format` (operation id `FormatCode`, a new endpoints file for the `code` area). Request: `language` (`json`, `sql` or `python`) and `code`. Answer 200: `code` (the formatted text) and `changed` (false when the formatted text equals the input). Rules: JSON is re-written by `System.Text.Json` with two-space indentation, keys in their order, number literals as written, duplicate keys kept, characters written literally (relaxed escaping); SQL goes through sqlparse with re-indentation and without changing keyword or identifier case, the result must keep the same tokens as the input (compare the token streams ignoring whitespace; when they differ, answer the input unchanged with `changed` false and log a warning with the language and code length), and a leading `-- output: name` line stays the first line, untouched; Python goes through `ruff format` with the tool's defaults and target version py314. Formatting is idempotent: formatting an answer returns it with `changed` false. Line endings in the answer are `\n`; trailing whitespace at the end of the text is removed and no final newline is added. Errors, in the service's `ErrorDto` shape: 422 `syntax_error` with the tool's message, the 1-based `line` and `column` when the code cannot be parsed (JSON reader error, Ruff parse failure; for SQL, unbalanced parentheses or an unterminated string or comment detected before sqlparse runs); 400 `unsupported_language` for any other language (Markdown included); 400 `code_too_large` over `CodeTools:MaxCodeKiB`; 503 `code_tools_unavailable` when a tool is missing or times out. One structured log line per call: language, input length, outcome, duration, Organization id, never the code. The endpoint is Organization-scoped like the rest and appears in the OpenAPI document. Document it in `services/titration/README.md`.

## Acceptance

1. A one-line ChartSpec answers 200 with one property per line, two-space indentation, the keys in the order sent and `1.0` still `1.0`.
2. SQL with a first line `-- output: pending`, the parameters `:period_start`, `:period_end`, `:service_line` and a `--` comment in the middle answers 200 with that first line unchanged, every parameter and comment present, and more lines than the input.
3. Python `x=ctx.read( "a" )` answers 200 with `x = ctx.read("a")`.
4. Sending any 200 answer back answers 200 with the same `code` and `changed` false.
5. JSON `{"a":}` answers 422 `syntax_error` with line 1 and a column; Python `def f(:` answers 422 `syntax_error` with line 1; SQL `select (1` answers 422 `syntax_error`.
6. `language` `markdown` answers 400 `unsupported_language`; a code longer than 128 KiB answers 400 `code_too_large`.
7. The OpenAPI document lists `FormatCode`.
8. The titration log has one line per call with the language and the outcome and never contains the code sent.

## Constraints

- The use case does not know which page or tool called it.
- SQL is never rewritten: only whitespace may change (the token check enforces it).
- No PHI in logs (AGENTS.md rule 12): code may contain it.
- CQRS and validation at the edge (AGENTS.md rule 11).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency beyond the ones this spec names without stating it in the report.

## Out of scope

- Calling the endpoint from the web, the Assistant or the MCP (epics 03 and 04).
- Problems and suggestions (epics 06 and 07).
- Formatting anything stored: no migration, no change to Save version or Add block.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (`pnpm --filter @titration/titration test`, or the workspace's own test script as its `package.json` names it).
- The service builds and its OpenAPI document regenerates; `pnpm --filter @titration/web check` is green when the contract changed.
- Structured logs with ids, no protected health information, no secrets; the code text is never logged.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
