# Ticket 01 · The stored model of a page analysis

Feature: `analysis-artifact` · Epic: `02-analysis-model` · Size: L · Depends on: none

## Read first

- `docs/modules/02-analysis/analysis-artifact/brief.md` (the feature)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (the contracts of this ticket come from it)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `services/titration/README.md`
- `services/titration/Titration.Domain/Analyses/` (`Analysis.cs`, `AnalysisLifecycle.cs`, `AnalysisDeletion.cs`), `Titration.Application/Analyses/` (`AnalysisGuard.cs`, `AnalysisDto.cs`, the create and get handlers), `Titration.Api/Analyses/AnalysesEndpoints.cs`
- `Titration.Infrastructure/Database/Migrations/` (the next number is 034; names are `NNN_snake_case.sql`) and `ProductDatabase.cs`
- `apps/web/src/services/titration/index.ts` (named aliases over the generated types) and `services/mcp` (its client is generated from `services/titration/openapi/titration.json`)

## Requirement

Use cases: **CreatePageAnalysis**, **GetAnalysis** (extended), **ListConversationAnalyses**, **DeletePageAnalysis**, **DeleteConversationAnalyses**.

An analysis has a `model`: `blocks` (every analysis that exists today) or `page`. A page analysis has a title, the conversation it belongs to (`conversationId`, an opaque text), where it came from (`origin`: `{ "kind": "assistant" }` or `{ "kind": "playbook", "name": "…" }`), a `revision` (an integer that starts at 0 and goes up by one with every write of its page or of a calculation), a page (its source, absent until written) and calculations. It is always a draft; it has no blocks, no views of its own, no folder, no versions.

Endpoints, all scoped to the Organization of the request:

- `POST /analyses/pages` with `{ title, conversationId, origin }` answers 201 with the analysis.
- `GET /analyses/{id}` answers both models. For a page analysis: `id`, `title`, `model`, `lifecycle` (`draft`), `origin`, `conversationId`, `revision`, `page` (`{ source }` or null), `calculations` (each `name`, `language`, `parameters`, `reads`, `code`, `revision`), `updatedAt`. A block analysis gains `model` `blocks` and is otherwise unchanged.
- `GET /analyses?conversationId=<id>` lists the page analyses of that conversation (id, title, origin, revision, updatedAt), newest first. Without that query the list is the earlier library and never includes a page analysis.
- `DELETE /analyses/{id}` on a page analysis removes it with its calculations.
- `POST /analyses/pages/delete-by-conversation` with `{ conversationIds: [...] }` removes the page analyses of those conversations and answers 204, also when there are none.
- Every other endpoint that takes an analysis id and works on blocks, views, runs, versions or publishing answers 409 `analysis_is_a_page` ("This analysis is a page; it has no blocks.") for a page analysis.

The OpenAPI document is regenerated; `apps/web` and `services/mcp` still build.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a valid body, when `POST /analyses/pages` is sent, then the answer is 201 with `model` `page`, `lifecycle` `draft`, `revision` 0, `page` null, `calculations` empty, and the `conversationId` and `origin` sent.
2. Given that analysis, when `GET /analyses/{id}` is sent with another Organization, then the answer is not 200 and holds nothing of it.
3. Given a title that is empty, a missing `conversationId` or an `origin.kind` that is neither value, then the answer is 400 `invalid_body`.
4. Given two page analyses of one conversation and one of another, when `GET /analyses?conversationId=<first>` is sent, then exactly the two are listed, newest first; `GET /analyses` lists none of the three.
5. Given a page analysis, when `POST /analyses/{id}/blocks`, `POST /analyses/{id}/runs`, `GET /analyses/{id}/versions` or `PUT /analyses/{id}` is sent, then each answers 409 `analysis_is_a_page`.
6. Given a block analysis, then `GET /analyses/{id}` carries `model` `blocks` and every earlier field as before.
7. Given `POST /analyses/pages/delete-by-conversation` for a conversation, then its page analyses answer 404 afterwards and those of other conversations are still there; a second identical request answers 204.

## Constraints

- Nothing stored is migrated and no existing row changes meaning: existing analyses are `blocks` by default.
- The block tables, their handlers and the workbook pages are not edited beyond the guard (pending row 252 removes them later).
- Every query is scoped to the Organization; a test guards it (AGENTS.md rule 20).
- One handler per use case, named as above; handlers never call each other (`backend` skill).
- A contract change updates its consumers in the same change: the web's aliases and the MCP client must build.
- No protected health information in any log; log the analysis id and the conversation id.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Writing a page or a calculation (`02-write-calculation`, `03-write-page`).
- Any run or result (`03-calculation-runs`).
- Save to Library, versions and publishing (`analysis-versions`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
