# Ticket 01 · ADR: the code service

Feature: `code-editor-assist` · Epic: `01-design-fold` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 15, 19)
- `/home/andres/Helios/titration/.claude/workflow/features/code-editor-assist/brief.md` (decisions 1-20)
- `docs/decisions/README.md` and `docs/decisions/0029-analysis-blocks-as-limited-processes.md` (format, and the runtime this service must stay independent of)
- `docs/decisions/0012-helios-ui-component-library.md` (CodeMirror behind an adapter, Shiki for read-only code)
- `docs/decisions/0019-analysis-runs-execution.md`

## Requirement

Write one ADR, numbered with the next free number in `docs/decisions/` at the time of writing, titled "Code service: formatting, problems and suggestions for the one code editor". It records, as decisions with their reasons and the alternatives rejected: (a) a code service lives inside the titration service as use cases behind one port per concern, with JSON handled in .NET, Python by Ruff and SQL formatting by sqlparse, SQL problems by SQLite itself; (b) its tools are pinned in their own environment, separate from the analysis runtime of ADR 0029, with their own process runner, timeout and concurrency, and it does not depend on any external Python runtime; (c) the formatting rule: every door through which the Assistant delivers code (page tools and MCP tools, today in Analysis, later in CDS Hooks and Transforms) formats it through this service before it reaches a draft or storage, code a person types is saved as written, and nothing is reformatted while the person types; Format is a visible action and a shortcut; (d) one implementation serves the Assistant's doors and the person's Format, so both give the same text; (e) problems are advisory and never block Run block, the run remains the only place that says what the service answered; (f) the catalog of views used for problems and suggestions is cached per Organization for 30 seconds, the one exception to "nothing is cached" in the HFS data source, and why; (g) the known limits: SQLite messages are terse English, the error position for SQL uses `sqlite3_error_offset` through a direct import and falls back to the name in the message, the local SQLite may differ from the FHIR server's; (h) rejected: formatters in the browser (two implementations, the MCP door uncovered), sqlglot (rewrites SQL), sqlfluff (slow, rejects valid SQLite), sql-formatter (needs Node inside the .NET service), Monaco (ADR 0012). Add the ADR to the index in `docs/decisions/README.md` if that file lists ADRs.

## Acceptance

1. A file `docs/decisions/NNNN-code-service.md` exists with the next free number and the sections the other ADRs use.
2. It contains the sentences "saved as written" and "every door" in the formatting rule, names Ruff, sqlparse and SQLite, and names ADR 0029 as the runtime it stays independent of.
3. It states the 30 second catalog cache as an exception and names the rejected alternatives sqlglot, sqlfluff, sql-formatter and Monaco.
4. `docs/decisions/README.md` lists it when that file is an index.

## Constraints

- English. One decision per ADR section, no code.
- Vocabulary (AGENTS.md rule 9): the Assistant, a Conversation, Save version, transform, Organization; never "chat", "commit", "mapping", "tenant".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency beyond the ones this spec names without stating it in the report.

## Out of scope

- Any code or configuration.
- Changing ADR 0012, 0019 or 0029.

## Definition of done

- English everywhere; vocabulary of AGENTS.md rule 9.
- Nothing committed; the report lists the files touched.
