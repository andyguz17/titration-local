# Ticket 01 · Catalog store and endpoint

Feature: `assistant-connection` · Epic: `04-commands` · Size: L · Depends on: `01-contract-and-service/03-conversations-create-and-list`

## Read first

- `docs/decisions/0015-assistant-contract.md` (`GET /catalog`, Persistence `commands`, Sample commands, Headers)
- `docs/design/modules/00-shell/brief.md` (Walkthrough point 8: the three groups; Action catalog)
- `docs/design/modules/06-admin/brief.md` (Assistant capabilities edits the catalog per role: the same rows)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-connection/brief.md` (decisions 1 and 2)
- `AGENTS.md` (rules 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/README.md` (Configuration, Database), `services/assistant/src/config/app-config.ts`, `services/assistant/migrations/`, `services/assistant/src/capabilities/`

## Requirement

The catalog of commands lives in PostgreSQL and is served per page kind and role.

- Configuration: `ASSISTANT_SAMPLE_COMMANDS` (`true` or `false`, default `false`), typed like the other settings and documented in the README table.
- Migration `0005_commands.sql`: table `commands` with primary key (`organization_id`, `name`), columns `label` (text), `description` (text), `policy` (text: `answers` | `proposes` | `does`), `pages` (jsonb, list of page kinds, or null for every page), `roles` (jsonb, list of `viewer` | `editor`), `sample` (boolean, default false), `starter` (text, nullable), `created_at`. The migration inserts three product-default rows with `organization_id` `*`:
  - `explain` · label "Explain" · description "Explain what is on this page or a term in plain words" · `answers` · pages null · roles `["viewer","editor"]` · sample false · starter "Explain what this page shows".
  - `propose-sample` · "Propose (sample)" · "Shows how a proposal looks in the conversation; development only" · `proposes` · pages null · roles `["editor"]` · sample true · starter null.
  - `do-sample` · "Do now (sample)" · "Consults the de-identified sample and lists what needs attention; development only" · `does` · pages null · roles `["editor"]` · sample true · starter "List what needs attention".
- Use case `GetCatalog` (query) at `GET /catalog?page=<page kind>`, headers `X-Organization-Id`, `X-User-Id`, `X-User-Role` required; `page` must be one of the ten page kinds of the ADR (`invalid_query` otherwise, a new 400 code added to the ADR's list by this ticket). It returns `{"commands":[{name, label, description, policy}], "starters":[{command, text}]}`: rows whose `organization_id` is `*` or the caller's, whose `pages` is null or contains the page kind, whose `roles` contains the caller's role, and whose `sample` is false or the flag is on; an Organization row with the same `name` as a `*` row replaces it. Commands ordered by policy (`answers`, `proposes`, `does`) then name; starters are the commands with a non-null `starter`, in the same order. Without a database: 503 `conversation_store_unavailable`.
- A `CatalogStore` interface with the PostgreSQL implementation, beside the conversation store; a `lookupCommand(organizationId, name, role, pageKind)` method the next ticket uses, returning the row or the reason (`not_found`, `not_allowed`).
- `GET /capabilities` is unchanged.
- README: the endpoint, the table, the three default rows and the flag.

## Acceptance

1. E2e against a database: as editor on `home` with the flag on, `GET /catalog` returns the three commands in the order explain, propose-sample, do-sample, and two starters; as viewer, only `explain` and one starter; with the flag off, as editor, only `explain`; `page=nowhere` answers 400 `invalid_query`; a row inserted for `northgate-health` with name `explain` and another label replaces the default for that Organization and not for `other-org`.
2. Unit tests cover the filter rules on the store with an in-memory double or on the query with fixtures.
3. `pnpm --filter @titration/assistant check`, `test` and `test:e2e` green.

## Constraints

- Every query filters by `organization_id IN ('*', :org)`; `*` rows are read-only product defaults (nothing writes them after the migration).
- Vocabulary (rule 9): Organization, Assistant; the labels exactly as above.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Running a command (ticket 02); Admin editing; the web side.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
