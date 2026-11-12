# Ticket 04 · The analysis compute runtime

Feature: `analysis-runs` · Epic: `02-run-engine` · Size: M · Depends on: `02-run-engine/01-adr-and-run-schema`

## Read first

- `docs/modules/02-analysis/analysis-runs/brief.md` (Contracts and data: how Python runs in isolation; "Deliberately hidden": kernel and sandbox)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decision 12
- `docs/decisions/0017-transform-python-execution.md`, `0019-analysis-runs-execution.md`
- `docs/modules/08-transforms/transforms-workbench/execution-contract.md` (public interface and seam, output and completion, conformance)
- `AGENTS.md` (rules 1, 2, 11, 12, 13, 14)
- `.agents/skills/backend/SKILL.md`
- `services/titration/Titration.Infrastructure/Transforms/README.md` (the enforced profile), `Transforms/Runtime/Dockerfile`, `worker.py`, `guest.py`, `ContainerProcess.cs`, `ContainerTransformExecutor.cs`, `ExecutionSchemas.cs`, `binding.schema.json`; `Titration.Application/Transforms/Execution/ExecutionContract.cs`, `execution.schema.json`; `Titration.Tests/Transforms/ExecutionConformanceTests.cs`, `execution-conformance.json`, `ContainerExecutionTests.cs`

## Requirement

An Application seam for analysis compute with one adapter today:

- `IAnalysisCompute` in `Titration.Application/Analyses/Compute/`: one asynchronous operation `Execute(request, cancellationToken)` with `request` = caller context, the exact code (SHA-256 recorded), the parameters, the named inputs (each a table: columns and rows, as the run outputs store them), the trusted policy (deadline, memory, input and result bounds) and an optional bounded observer for stdout and stderr; result = `Completed { outputs: [{ name, kind: table | chart | measures | value, title?, unit?, payload }], stdoutTail, stderrTail, elapsedMs }`, `Failed { reason (stable), details (bounded stderr tail or the error line), category: user-error | timed-out | limit-exceeded }`, `Busy` (not started; the caller may try later), or `Indeterminate` (never replayed). No start, poll or kill operations. A portable JSON schema `analysis-execution.schema.json` (`urn:titration:analysis-execution:1`) for the request and the completion; both are validated before dispatch and before acceptance, like Transforms.
- Infrastructure adapter `ContainerAnalysisCompute` reusing `ContainerProcess` and the supervisor `worker.py` (shared; factor what both runtimes need, do not copy), with a new image `services/titration/Titration.Infrastructure/Analyses/Runtime/Dockerfile` (`titration-analysis-runtime:1`): the same pinned Python 3.14 base, pandas pinned to its current stable release and recorded by version and wheel hash, the analysis guest binding `analysis_guest.py`. No validator stage, no .NET inside. Typed options `AnalysisRuntime` (`Image`, `Engine` Docker, `DeadlineSeconds` 600, `MemoryMiB` 1024, `Cpus` 1, `MaxInputMiB` 64, `MaxResultMiB` 32, `MaxOutputRows` 100,000, `MaxStreamKiB` 64, `Slots` 2); the same isolation profile as Transforms (no network, read-only root, private tmpfs, unprivileged uid, no host mounts). Inputs are written into the private workspace as files before the container starts; the result file is read after; stdout and stderr are drained concurrently and kept apart. Missing image or an unqualified engine fails closed with `Failed { reason: "Python is not available" }` and one safe log line at start-up.
- The binding, what a block's code sees: `ctx.read(name)` → a pandas DataFrame of the input with that name (missing name → a `user-error` naming it); `ctx.param(name)` → `period_start`, `period_end` (ISO strings), `service_line`; `ctx.output(name)` → a previous output as a DataFrame (tables), a dict (measures) or a value; `output(name, value, title=None, unit=None)`: a DataFrame → `table` (columns with inferred types, rows, `totalRows`, truncated at `MaxOutputRows` with `truncated: true`); a dict of name → number → `measures` (`[{name, value, unit}]`, `unit` applies to all when given); an int or float → `value` with its unit; a dict with a `spec` key → `chart` (passed through for the service to validate; ticket 05). Output names must be identifiers; a repeated name is a user error. `print` goes to stdout, bounded. Any exception ends the block as `user-error` with the exception line as `details` (the last traceback frame of the user's code, never the binding's internals).
- Conformance: `analysis-execution-conformance.json` with cases that any adapter must pass (echo a table, measures from a dict, a value with unit, a user error with a safe detail, a timeout against a 2-second policy, an input over the bound, an output over the row bound truncated, a repeated name), run by one xUnit suite against the real container and against an exact-request recorded adapter used only in tests.
- `services/titration/README.md` links an implementation note `Titration.Infrastructure/Analyses/README.md` (build command, options, the binding reference table, the measured profile).

## Acceptance

1. Given the image built (`docker build -t titration-analysis-runtime:1 -f services/titration/Titration.Infrastructure/Analyses/Runtime/Dockerfile services/titration`), when the conformance suite runs, then every case passes against the container and against the recorded adapter.
2. Given code `df = ctx.read("pending"); output("n", len(df), unit="rows")` with a 10-row input, then `Completed` with one `value` output `10`, unit `rows`.
3. Given code `import time; time.sleep(5)` under a 2-second deadline, then `Failed { category: timed-out, reason: "Timed out after 2 s" }` and the container is gone.
4. Given code `1/0`, then `Failed { category: user-error }` with `details` containing `ZeroDivisionError` and no path of the runtime.
5. Given the image missing, then `Execute` answers `Failed { reason: "Python is not available" }` without throwing.

## Constraints

- No public port, no new Aspire resource (ADR 0017 consequences; rule 14 does not apply to a one-shot container); Docker needed, documented.
- The adapter is replaceable: nothing above Infrastructure references Docker, images or files; the schema and the conformance cases are the contract the future execution service must honour.
- Process content (stdout, stderr, code, rows) never reaches logs or traces.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report (pandas and the shared supervisor refactor are expected and must be stated).

## Out of scope

- Wiring to the worker (ticket 05); charts validation (05); measures semantics beyond the binding.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; the Transforms conformance suite still passes after the supervisor refactor.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green (container tests need Docker and the built image and fail, never skip, without them; say so in the report if the machine cannot run them).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
