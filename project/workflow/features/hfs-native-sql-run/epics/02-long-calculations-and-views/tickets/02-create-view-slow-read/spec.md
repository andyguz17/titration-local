# Ticket 02 · A test read that ran out of time keeps the view

Feature: `hfs-native-sql-run` · Epic: `02-long-calculations-and-views` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/brief.md`
- `docs/decisions/0037-views-made-by-the-assistant.md` (point 6: the view is usable at once; point 7: nothing removes a view by itself)
- `services/titration/Titration.Application/Analyses/CreateView/CreateViewHandler.cs`: `RequireAnswer` (lines 113-135) reads one row through the saved view and removes the view on any failure, a `TimedOut` included
- `services/titration/Titration.Application/Analyses/Data/DataResult.cs:3` (`DataFailureKind`: Unavailable, ViewNotAvailable, Rejected, TimedOut), `services/titration/Titration.Application/Analyses/CreateView/ViewRejections.cs`
- The endpoint `POST /analyses/views` in `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs:89,892,965`, the tool `titration_create_view` in `services/mcp/Titration/ViewTools.cs:74`
- `services/titration/openapi/titration.json` and how `services/mcp` and `apps/web` regenerate their clients from it (`services/mcp/README.md`, "The Titration client")
- Tests: `services/titration/Titration.Tests/Analyses/CreateViewTests.cs`, `services/mcp/Titration.Mcp.Tests/ViewToolTests.cs:48,72`
- `services/titration/README.md` line 107 ("removes it again otherwise")

## Requirement

`CreateView` tells two outcomes of its one-row test read apart:

- **HFS answers that the view cannot be read** (rejected, not answerable): as today, the view is removed and the request is refused with `not-answerable`.
- **The read ran out of time**: the view is kept. A slow read says nothing about the definition, and on a large resource type the first read can be slow. The answer is the created view with a field `checked` that is `false`; when the row was read it is `true`.

The tool `titration_create_view` passes it on: when `checked` is false its result text says the view was saved and its first read did not finish in time, so it has not been checked.

Every other failure (HFS unavailable) keeps today's behaviour.

## Acceptance

1. Given the test read answers a row, the answer is 201 with `checked` true.
2. Given the test read runs out of time, the answer is 201 with `checked` false, the view exists afterwards, it is added to the kept profile as any new view, and the list of views is forgotten as today.
3. Given HFS rejects the read, the view is removed and the answer is the `not-answerable` refusal, as today.
4. The OpenAPI document carries the field, and the generated clients of `services/mcp` and `apps/web` are regenerated from it.
5. The tool's result names the unchecked case in plain words.

## Constraints

- The field is `checked`, a boolean, always present in the answer.
- A log line records the kept, unchecked view with the Organization id and the view name, no data.
- `services/titration/README.md` ("The views seam") says what happens in each case.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Reading the row again later or marking the view checked afterwards.
- Any change to how long the test read may take (it is an interactive read: `Hfs:TimeoutSeconds`).
- The page: no control or copy changes.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check`, `pnpm --filter @titration/titration test`, `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green; `pnpm --filter @titration/web check` is green after the types are regenerated.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
