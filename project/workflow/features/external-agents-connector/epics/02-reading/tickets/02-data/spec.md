# Ticket 02 · The data: describe, query, add a view

Feature: `external-agents-connector` · Epic: `02-reading` · Size: M · Depends on: `01-door/02-behind-the-door`

## Read first

- `.agents/skills/backend/SKILL.md`
- `docs/modules/14-external-agents/connector-analyses/brief.md`: `describe_data`, `query`, `add_view`, "Answer of every tool"
- `docs/decisions/0044-peek-first-confirm-on-the-whole.md`
- `services/connector/guides/data.md` and `guides/calculations.md`: the words and fields the agent is taught; the tools must answer exactly those
- `services/mcp/README.md` and the sources of `hfs_run_sql`, `titration_list_views`, `titration_get_data_profile`, `titration_get_data_shape`, `titration_get_resource_shape`, `titration_create_view`
- `services/connector/README.md`, an existing tool and the clients of ticket `01-door/02-behind-the-door`

## Requirement

1. **`describe_data`** (reads only): input `{about?: string, resource?: string}`, at least one.
   - With `about`: the views that have to do with those words, each `{name, description, resourceType, available, columns: [{name, type, description, filled, from?, to?}]}` (`filled` and the date range from the data profile when it has them), then the names of the other views, and the resource types the data holds that no view shows.
   - With `resource`: the shape of that FHIR resource type: its elements with how often each is filled, and which of them no view has.
   - A view that cannot be read now is listed with `available: false`.
2. **`query`** (reads only): input `{sql, over?: "sample" | "all", limit?: 1..500, patients?: 1..1000}`; `over` defaults to `sample`, `limit` to 50; `patients` only with `sample`. Answers `{columns, rows, truncated, sample?}` with `trust`:
   - `over: "all"` → `trust: "quotable"`
   - a sample → `trust: "sample"` with the reason in one sentence, and `sample: {complete, fidelity, basis, stop, patients?}` as `guides/data.md` names them. When the data service did not sample on that call, the answer says the query read all the data and is `quotable`.
   - Anything but one SELECT (a WITH may start it) is a problem, not an error. A column or view that does not exist is a problem that lists the columns of the views named, or the views there are. A read of all the data that runs out of time is a problem whose `fix` says to make it a calculation of an analysis.
3. **`add_view`** (changes): input `{definition}` (a ViewDefinition as `guides/data.md` describes it). Answers the view and its first rows with `trust: "sample"`. A refusal (a name taken, an invalid path) is a problem with the reason and how to fix it. Only a key whose role is `editor` may call it; a `viewer` gets a problem that says so.
4. Each internal tool used is added to the used-tools contract. Every sentence is the door's own.
5. Logs never carry SQL, rows or a definition.

## Acceptance

1. `query {sql: "select 1"}` answers `trust: "sample"` (fake upstream that samples) and with `over: "all"` answers `quotable`.
2. `query {sql: "delete from x"}` answers a problem and calls nothing behind the door.
3. A fake upstream refusal for a missing column is answered as a problem that lists the columns it gave.
4. `describe_data {}` answers a problem asking for `about` or `resource`.
5. `add_view` with a viewer's key answers a problem and calls nothing behind the door.
6. No answer matches `/titration_|hfs_/`.

## Constraints

- Nothing outside `services/connector` changes.
- Answers stay under 100,000 characters: rows are cut and `truncated` says so.

## Out of scope

- Analyses (epic 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/connector check` and `pnpm --filter @titration/connector test` are green.
- Nothing committed; the report lists the files touched.
