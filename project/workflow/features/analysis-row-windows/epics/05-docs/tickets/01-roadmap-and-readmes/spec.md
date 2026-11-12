# Ticket 01 · The roadmap line and a pass over the READMEs

Feature: `analysis-row-windows` · Epic: `05-docs` · Size: S · Depends on: `04-assistant-reads-structure/01-mcp-table-sample`, `04-assistant-reads-structure/02-client-tool-cut`

## Read first

- `AGENTS.md` (rules 3, 4, 9, 13)
- `CONTRIBUTING.md` (lines 23 and 24: every feature pull request moves its line in `ROADMAP.md`)
- `.agents/skills/commit-and-pr/SKILL.md` (line 40)
- `ROADMAP.md`: the Analysis list of what is built (its line format: sentence · date · link) and the "Last updated" line
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-row-windows/brief.md`
- `services/titration/README.md`, `apps/web/README.md`, `packages/ui/README.md`, `services/mcp/README.md`, `infra/compose/README.md`, `infra/compose/.env.example`
- `docs/design/modules/02-analysis/brief.md` Decision log v6 (it says "serving rows in windows is tracked in #116")

## Requirement

1. `ROADMAP.md` gains one line in the Analysis list of what is built, in that list's format and in plain words: result tables load their rows as the person scrolls, and a query that returns more than 100,000 rows says so. It carries the month, and the link to issue #116 (the pull request link is added by the committer when the pull request exists). The "Last updated" line carries today's date.
2. Each README is checked against what the earlier tickets built and corrected where it is not true or not complete:
   - `services/titration/README.md`: the rows route beside the CSV download; `AnalysisRuns__RowWindowRows` in the options table; what the analysis and the run carry; one row more and the three table fields in "Query blocks".
   - `apps/web/README.md`: the row windows in "Stores"; the dated note on the result table.
   - `packages/ui/README.md`: the windowed `TableVirtualBody` in "List and detail".
   - `services/mcp/README.md`: the table sample and its option.
   - `infra/compose/README.md` or `.env.example`, where the HFS variables are listed: `HFS_SOF_SQLQUERY_MAX_ROWS` and why it is one above the cap.
3. Nothing is duplicated: a fact that already lives in one README or in ADR 0014 is linked, not repeated (rule 3). No file is copied or versioned (rule 4).

Decision log v6 of the Analysis brief is history and is not edited; v13 already records this feature.

## Acceptance

1. `ROADMAP.md` has exactly one new line under Analysis that contains `#116` and the word `rows`; its "Last updated" line carries today's date.
2. `grep` finds `outputs/{name}/rows` (or the route as the README writes routes) and `AnalysisRuns__RowWindowRows` in `services/titration/README.md`, `HFS_SOF_SQLQUERY_MAX_ROWS` under `infra/compose/`, `TableVirtualBody` with the word `total` in `packages/ui/README.md`, and `sample` in `services/mcp/README.md`.
3. No README sentence says that a block result or a run carries every row of a table.
4. `git status --short` lists only `ROADMAP.md` and README or `.env.example` files.

## Constraints

- Plain words; vocabulary of rule 9 (never "import", "sync", "chat", "tenant", "mapping").
- No code change.
- Follow the existing structure of each file; add a dated line where the file keeps dated lines.

## Out of scope

- The feature brief status under `docs/modules/` (this feature came from an issue and has none).
- New ADRs.

## Definition of done

- The four acceptance statements hold.
- `pnpm check` at the root is green (documentation checks, if any, included).
- Nothing committed; the report lists the files touched.
