# Ticket 02 · Selection starters in the catalog

Feature: `assistant-selection-ask` · Epic: `02-selection-context-and-starters` · Size: M · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/assistant-selection-ask/brief.md` (decisions 2, 3, 6)
- `docs/design/modules/00-shell/brief.md`, point 7 (the two starter lists)
- `docs/modules/00-shell/assistant-connection/brief.md` (the catalog: one source, filtered by page kind and role)
- `docs/decisions/0018-assistant-contract.md`, `GET /catalog`
- `AGENTS.md` (rules 1, 2, 8, 9, 11, 12)
- `.agents/skills/backend/SKILL.md` (migrations in name order, plain SQL)
- `services/assistant/src/conversation/catalog-command.ts` (`CatalogCommand`, `effectiveCommands`, `visibleCommands`), `catalog-store.ts`, `infrastructure/postgres-catalog-store.ts`, `get-catalog/` (request, query, handler, controller), `migrations/0005_commands.sql`, `migrations/0010_analysis_starters.sql`, `test/catalog.e2e-spec.ts`

## Requirement

The catalog knows selection kinds.

- Migration `0013_selection_starters.sql`: `commands` gains `selections jsonb` (null = the command is not tied to a selection). It inserts, for organization `*`, pages `["analysis-editor","analysis-document"]`, the eight commands below, `on conflict do nothing`.

| name | label = starter | policy | roles | selections |
|---|---|---|---|---|
| `explain-passage` | Explain this passage | answers | viewer, editor | `["text"]` |
| `rewrite-passage` | Rewrite it | proposes | editor | `["text"]` |
| `shorten-passage` | Make it shorter | proposes | editor | `["text"]` |
| `cite-run` | Cite the run | answers | viewer, editor | `["text"]` |
| `explain-point` | Explain this point | answers | viewer, editor | `["chart-point"]` |
| `why-changed` | Why it changed | answers | viewer, editor | `["chart-point"]` |
| `rows-behind` | Rows behind it | answers | viewer, editor | `["chart-point"]` |
| `annotate-point` | Annotate | proposes | editor | `["chart-point"]` |

  Descriptions in plain words, one line each (for example "Explain the selected passage in plain words", "Say why the selected point moved against the previous one").

- `CatalogCommand` gains `selections: readonly string[] | null`; the store reads it.
- `GET /catalog?page=<kind>&selection=<selection kind>`: `selection` is optional; when present it must match `^[a-z][a-z0-9-]{0,39}$`, otherwise 400 `invalid_query` naming it. The response keeps its shape `{ commands, starters }`:
  - `commands`: the page's commands as today (those with `selections` null) plus the commands whose `selections` contains the requested kind, all filtered by role and sample flag, ordered as today (policy, then name).
  - `starters`: when at least one command matched the selection kind, only those commands' starters; otherwise the page's starters as today. So an unknown kind (`table-row`) answers exactly like no `selection`.
- Without `selection`, commands tied to a selection are absent from both lists: the page's slash menu and starters do not change.
- The catalog cache key in the web (ticket 03) will be page plus selection; the service does not cache.

## Acceptance

1. Given the migrations applied, when `GET /catalog?page=analysis-document&selection=text` as an editor, then `starters` is exactly `["Cite the run","Explain this passage","Rewrite it","Make it shorter"]` (texts, in that order) and `commands` contains `cite-run`, `explain-passage`, `rewrite-passage`, `shorten-passage` plus the page's own.
2. Given the same as a viewer, then `starters` is `["Cite the run","Explain this passage"]`.
3. Given `selection=chart-point`, then `starters` is `["Explain this point","Rows behind it","Why it changed","Annotate"]`.
4. Given `selection=table-row`, then the response equals the one without `selection`; given `selection=Bad Kind`, then 400 `invalid_query`.
5. Given `page=analysis-editor&selection=text`, then the same four text starters; given `page=home&selection=text`, then home's starters (the eight commands are tied to analysis pages).
6. Given no `selection`, then none of the eight commands appears in `commands` or `starters`.
7. `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green with tests whose titles contain `selection`.

## Constraints

- One handler per query (CQRS); the existing `GetCatalogQuery` gains the optional selection kind, no second query.
- Validation at the edge with stable codes; every query scoped to the organization as today (`*` plus the caller's).
- The starter texts are exactly the eight above (decision 3). No others.
- Migrations are plain SQL applied in name order; never edit a shipped migration.

## Out of scope

- The web (ticket 03). Admin editing of selections (pending row 131). Executing the commands differently from today (they reach the model as any command).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
