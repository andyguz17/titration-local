# Ticket 01 · Titration hands a playbook to the Assistant

Feature: `playbook-install-and-use` · Epic: `05-assistant-uses-a-playbook` · Size: L · Depends on: `03-install-and-remove/02-install-and-remove`

## Read first

- `docs/modules/12-playbooks/playbook-install-and-use/brief.md` (Scope "Using it", scenarios S4 to S6, Planning notes: the Assistant's behaviour is not scripted)
- `.claude/workflow/features/playbook-install-and-use/brief.md` ("Contracts fixed here": Titration endpoints, Persistence, Logs; decisions 2 and 8) and `council/2026-11-26-playbook-as-stored-thing.md` beside it
- `AGENTS.md` (rules 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- The ADR written by `01-decision-and-authoring/01-adr` in `docs/decisions/`, and ADR 0035 (the page analysis and its write doors), ADR 0011 (persistence, `organization_id` first)
- The playbook catalog, its reader and the install built by epics 02 and 03 in `services/titration` (the Playbooks folders of `Titration.Api`, `Titration.Application`, `Titration.Infrastructure`, and their tests): this ticket reads the catalog and the install row through what they expose, it does not read files or the table a second way
- `services/titration/Titration.Application/Analyses/CreatePageAnalysis/` (`CreatePageAnalysisCommand.cs`, `CreatePageAnalysisHandler.cs`, `NewPageAnalysisFields.cs`: the hole to close)
- `services/titration/Titration.Domain/Analyses/Pages/AnalysisOrigin.cs`, `PageAnalysis.cs`, `Calculation.cs`
- `services/titration/Titration.Application/Analyses/Pages/` (`PageAnalysisDto.cs`, `IPageAnalysisWriter.cs`, `PageAnalysisRejections.cs`), `Application/Analyses/WritePage/`, `Application/Analyses/WriteCalculation/`
- `services/titration/Titration.Infrastructure/Analyses/Pages/` (`NpgsqlPageAnalysisWriter.cs`, `NpgsqlPageAnalysisReader.cs`, `StoredPageAnalysis.cs`) and `Titration.Infrastructure/Database/Migrations/036_page_analyses.sql`
- `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs` (`CreatePageAnalysis`), `Titration.Api/Organizations/RequestOrganizationContext.cs`
- `services/titration/Titration.Tests/Analyses/PageAnalysesPersistenceTests.cs`, `AnalysesOpenApiTests.cs`, `AnalysesMigrationsTests.cs`
- `services/titration/README.md` (the paragraph on `POST /analyses/pages`, and the OpenAPI section)
- `services/mcp/Titration/PageAnalysisTools.cs` (`PageOrigin`, `titration_create_page_analysis`), `ViewTools.cs`, `TitrationClient.cs`, `services/mcp/Program.cs`, `services/mcp/Titration.Mcp.Tests/PageAnalysisToolTests.cs`, `services/mcp/README.md`
- `apps/web/src/pages/conversation/AnalysisPanel.tsx` (`subtitleOf`: the only reader of `origin.name`; it is not changed) and `apps/web/src/services/titration/openapi.gen.ts` (regenerated)

## Requirement

Titration gives the Assistant what an installed playbook holds, and makes "from the playbook X" a stored fact that only Titration can write.

Use cases, named as the brief's contracts name them:

1. **List installed playbooks.** `GET /playbooks/installed` answers 200 with `{ "playbooks": [ { id, name, version, whenToUse } ] }` for the Organization of the request, ordered by name; `version` is the installed version. An Organization with nothing installed gets an empty list.
2. **Read a playbook's Guide.** `GET /playbooks/{id}/guide` answers 200 with `{ id, name, version, guide, workingNotes, analyses: [ { name, title, summary } ] }` (`guide` and `workingNotes` are the text of `guide.md` and `working-notes.md`; `analyses` come from `playbook.json`). It answers 404 when the playbook is not installed for the Organization of the request, an id the catalog does not hold included.
3. **Read a playbook, as an MCP tool.** `titration_read_playbook` takes the playbook id, calls use case 2 and returns the same content. When Titration answers 404 the tool result says the playbook is not installed and is not a tool failure.
4. **Create a page analysis from a playbook.** `POST /analyses/pages` accepts the origin `{ "kind": "playbook", "playbook": "<playbook id>", "analysis": "<analysis name>" }`. Titration copies that analysis's page and every calculation of it from the playbook into the new draft of the Conversation, in the same transaction that creates it, and stores `origin_kind = playbook`, `origin_name` = the playbook's `name` and `origin_version` = the installed version. The request never carries a page, a calculation or the playbook's display name. `titration_create_page_analysis` takes the same two values in its origin and passes them on.
5. **The analysis read carries the version.** Every read of a page analysis (`GET /analyses/{id}`, `GET /analyses?conversationId=`, the answer of the create) gives `origin` as `{ kind, name, version }`; `name` and `version` are null for an analysis the Assistant made on its own.

## Acceptance

1. Given `example-lab-reports-by-status` installed for the Organization, when `GET /playbooks/installed` is called, then it answers 200 and lists it with its `id`, its `name`, the installed `version` and a non-empty `whenToUse`. Given it is not installed, the list does not hold it.
2. Given the playbook installed, when `GET /playbooks/{id}/guide` is called, then it answers 200 with a non-empty `guide`, the `workingNotes` and at least one entry in `analyses` with `name`, `title` and `summary`. Given it is not installed, or the id is unknown, it answers 404 with the code `playbook-not-installed`.
3. Given the playbook installed, when `POST /analyses/pages` is sent with a title, a `conversationId` and the origin `{ kind: playbook, playbook: <id>, analysis: <a name the Guide read lists> }`, then it answers 201 and the analysis has `origin.kind` `playbook`, `origin.name` equal to the playbook's name, `origin.version` equal to the installed version, a `page` that is not null and one calculation for each calculation of that analysis in the playbook; `GET /analyses/{id}` answers the same.
4. Given the playbook not installed for the Organization, when the same request is sent, then it answers 409 with the code `playbook-not-installed` and no analysis exists for that Conversation.
5. When `POST /analyses/pages` is sent with the origin `{ "kind": "playbook", "name": "Anything" }` (a typed name, as accepted before this ticket), then it answers 400 `invalid_body` and nothing is created. No request can store a playbook origin except through the copy.
6. Given the playbook installed, when the origin names an analysis the playbook does not hold, then it answers 400 `invalid_body` naming the field and nothing is created.
7. Given an analysis created from the playbook, when the playbook is removed (`DELETE /playbooks/{id}/install`), then `GET /analyses/{id}` still answers 200 with the same `origin` (`kind`, `name`, `version`), the same page and the same calculations.
8. An origin `{ "kind": "assistant" }` behaves as before: 201, `origin.name` and `origin.version` null, `page` null, no calculations.
9. `GET /openapi/v1.json` describes `GET /playbooks/installed`, `GET /playbooks/{id}/guide`, the two fields `playbook` and `analysis` of the request origin and the field `version` of the read origin; the web's generated types are regenerated from it and the web still builds.
10. `tools/list` of the MCP gateway holds `titration_read_playbook`; calling it with the id of an installed playbook returns its Guide, and with one that is not installed returns a result saying so.
11. Every use case is scoped to the Organization of the request: a playbook installed for one Organization is not in another's installed list, its Guide read answers 404 for the other, and a create with a playbook origin from the other is refused with `playbook-not-installed`. A request without `X-Organization-Id` is refused as every other endpoint refuses it. Tests cover each of the three.

## Constraints

- The contract names of the workflow brief are used verbatim: `GET /playbooks/installed`, `GET /playbooks/{id}/guide`, `titration_read_playbook`, `playbook-not-installed`, `origin_kind`, `origin_name`, `origin_version`.
- Persistence: one new migration with the next free number adds the nullable column `analyses.origin_version` (the table and column style of `036_page_analyses.sql`); existing rows keep null. No backfill (everything stored is wiped on deploy).
- The copy is all or nothing: an analysis never exists with part of a playbook's calculations.
- The stored origin is a copy of values at creation time (name and version as text). Nothing about a saved analysis is read from the catalog or the install row afterwards; that is what keeps it working after Remove.
- The descriptions of the MCP tools say what each tool and parameter does. They never say when the model must use a playbook, never name a playbook, and never tie a kind of question to a playbook (owner rule: the Assistant's behaviour is not scripted per case).
- Structured logs, no PHI: the create logs the analysis id, Organization, Conversation id, origin kind, and for a playbook origin the playbook id and version; a refusal logs the playbook id, Organization and the rejection code; the Guide read logs the playbook id, version, Organization, outcome and duration. Never a title, a Guide text, page source or code. The MCP gateway keeps its one line per tool call.
- Vocabulary of AGENTS.md rule 9 in every description, message and README line: Assistant, Conversation, Organization, playbook; never "chat", "tenant", "mapping", "import", "sync".
- CQRS as in the rest of the service: one handler per query or command (rule 11); the endpoints only map.
- Decisions taken here, each the simplest reading of the brief:
  - (analyst) The request origin for a playbook is `{ kind: "playbook", playbook: <playbook id>, analysis: <analysis name> }`; `name` is no longer accepted in a request for any kind. The read origin is `{ kind, name, version }`.
  - (analyst) `playbook-not-installed` on the create is HTTP 409, like the other state refusals of the Playbooks endpoints; on the Guide read the 404 carries the same code. An id the catalog does not hold is treated as not installed in both.
  - (analyst) An analysis name the installed playbook does not hold is 400 `invalid_body` naming the field `origin.analysis`.
  - (analyst) The title stays required and is the one the request sends, as today; the playbook's analysis `title` is offered by the Guide read, not forced.
  - (analyst) The copied analysis is created at revision 1 with its page and calculations at that revision; an analysis without a playbook stays at revision 0.
  - (analyst) The copy stores the page and calculations as the catalog's reader loaded them, in the stored shape the write doors produce; it calls no other service. Their validity is the job of the format reader and the CI check of epic 02.
  - (analyst) The installed version is read from the install row; the content copied is the catalog's playbook of that id (one version per id exists in this feature; `playbook-update` decides the rest).
  - (analyst) `GET /playbooks/installed` wraps its list as `{ "playbooks": [...] }`; if `GET /playbooks` of epic 02 uses another wrapper name, use that one for both.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Anything in `services/assistant` (ticket 02): the turn context, the skill text.
- The web: `AnalysisPanel.tsx` already shows "from the playbook" with `origin.name`; only the generated types change. The version is not shown anywhere.
- Report pieces of a playbook, a newer version of an installed playbook, deleting views on Remove.
- Any rule in Titration or the gateway that decides which playbook answers a question.
- Changing Install, Remove, the catalog endpoints or the requirements check of epics 02 and 03.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: handlers and endpoints for the two reads (installed, not installed, unknown id, another Organization); the create with a playbook origin (copy, origin fields, not installed, unknown analysis, typed name refused, another Organization, analysis kept after Remove) against the real database as `PageAnalysesPersistenceTests.cs` does; the migration; the OpenAPI document; the MCP tools in `Titration.Mcp.Tests` (`titration_read_playbook` both outcomes, the origin passed on).
- `pnpm --filter @titration/titration check` and `test`, `pnpm --filter @titration/mcp check` and `test`, and `pnpm --filter @titration/web check` (regenerated types) are green.
- `services/titration/README.md` describes the two endpoints, the playbook origin of `POST /analyses/pages`, `origin.version` and the refusal; `services/mcp/README.md` lists `titration_read_playbook` and the origin of `titration_create_page_analysis`. The sentence that says an origin is `{ "kind": "playbook", "name": "…" }` is corrected.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
