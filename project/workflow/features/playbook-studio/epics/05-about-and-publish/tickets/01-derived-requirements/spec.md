# Ticket 01 · What the draft needs from the data, worked out

Feature: `playbook-studio` · Epic: `05-about-and-publish` · Size: M · Depends on: `03-pieces/03-report-as-piece`

## Read first

- `docs/modules/12-playbooks/playbook-studio/brief.md` and the workflow brief `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/brief.md` (Givens: requirements are worked out on the server, never typed)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/design/modules/12-playbooks/brief.md` ("Walkthrough and why", "Patterns fixed here")
- Artboards, in `docs/design/mockups/conversation-first/project/`: `Studio-About.dc.html` (the field "What it needs from the data")
- `docs/decisions/0038-playbooks-as-files-in-titration.md` (point 5 and the amendment of 2026-12-04: what `mustSupport` and the value-required extension mean), `.agents/skills/playbook-authoring/SKILL.md` (the format of `requirements.json`)
- The existing check and format: `services/titration/Titration.Application/Playbooks/` (`Playbook.cs` with `PlaybookRequirement` and `PlaybookDataRequirement`, `IRequirementsChecker.cs`, `RequirementsChecker.cs`, `PlaybookState.cs`), `services/titration/Titration.Infrastructure/Playbooks/` (`PlaybookFormat.cs`, `PlaybookElementPaths.cs`), `services/titration/Titration.Tests/Playbooks/` (`PlaybookViewsMatchRequirementsCheck.cs`, `RequirementsCheckerTests.cs`, `PlaybookFormatRequirementsTests.cs`)
- What a page analysis reads: `services/titration/README.md` ("What work reads"), `services/titration/Titration.Domain/Analyses/Pages/Calculation.cs`, `services/titration/Titration.Application/Analyses/ListViews/`
- A native example of the result: `services/titration/playbooks/lab-reports-by-status/requirements.json` and its `views/lab_reports_by_status_reports.json`
- The draft store this ticket reads, from `02-studio-and-draft/01-draft-store`, the pieces from `03-pieces/02-analysis-as-piece` and `03-pieces/03-report-as-piece`, and the draft's files from `04-guide-and-source/04-working-notes-source-download`

## Requirement

The use case `GetPlaybookDraftRequirements` (a query, in `Titration.Application/Playbooks/Drafts/` with the other use cases of a draft): the requirements of a draft are worked out from what its pieces read and checked against the Organization that owns the draft. Nobody types them and nothing stores a typed list.

1. **What is read.** For every analysis among the draft's pieces: the views its current calculations read, followed the way the service already follows them ("What work reads": a SQL calculation as a query, a Python one through the calculations and views it reads). A report adds none of its own: it reads its analysis, which is a piece too. The Guide adds none.
2. **What a requirement is.** One requirement per FHIR resource type the views read. Its `dataRequirement` has the shape `requirements.json` already has and `RequirementsChecker` already checks: `type` is the resource type of the views; `mustSupport` is every element those views read, in columns, `where` and `forEach`, by the same rule the test `PlaybookViewsMatchRequirements` holds the native playbooks to, in a stable order with no repeats. No `codeFilter`, no value-required extension and no `dateFilter` are worked out in this feature: what a view narrows stays in the view (ADR 0038, amendment of 2026-12-04, "Not expressible"). A draft with no analysis, or whose analyses read no view, has no requirements.
3. **Plain words.** Each requirement carries a `label` a person reads ("Laboratory reports", never a path, a resource type name on its own in code form or a URL) and a `neededFor` sentence that names the analyses of the draft that read it. The label comes from the description of the view it was worked out from and, when the view has none, from a plain name of the resource type.
4. **Checked.** The list is checked with `IRequirementsChecker` for the draft's Organization, exactly as the catalog checks a playbook. Each entry answers `met` true or false and a `note`: null when met; when not met, one plain sentence of what is missing. When the data could not be asked, the answer says so (`checked` false) and no entry is reported as met.
5. **The route.** `GET /playbook-drafts/{id}/requirements` (operation `GetPlaybookDraftRequirements`), scoped by `X-Organization-Id`, answers 200:

   ```json
   { "checked": true,
     "items": [ { "label": "…", "neededFor": "…", "dataRequirement": { "type": "DiagnosticReport", "mustSupport": ["category", "status", "issued"] }, "met": true, "note": null } ] }
   ```

   `items` are ordered by `dataRequirement.type`. A draft of another Organization, or one that does not exist, answers 404 `draft_not_found`.
6. **Recomputed.** The answer always follows the pieces as they are now: after a calculation of a piece is written or deleted, a piece is added or a piece is removed, the next read shows the new list, with no action by anyone.
7. **The file.** `requirements.json` among the draft's files (`GET /playbook-drafts/{id}/files` and `/download`) is this result in the format of a native playbook: an array of `{ "label", "neededFor", "dataRequirement" }`, without `met` or `note`. The files are built by the one package builder of `04-guide-and-source/04-working-notes-source-download`, which Publish reuses; this ticket gives that builder the list (the unchecked form of this use case) and replaces whatever it wrote before. There is one source for the list. Read with the existing format reader the file loads with no rejection, and the test that holds the native playbooks' views to their requirements holds for the package: the builder writes the views under the playbook's prefix, which changes their names and not what they read.
8. **An analysis whose reads cannot be followed** (the README's "unresolved": a `ctx.read` that is neither a view nor a calculation, Python that opens the network) adds no requirement and writes one Warning log line with the draft id and the analysis id.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a draft whose analysis has a SQL calculation over a view of `DiagnosticReport` that reads `status` and `issued`, when `GET /playbook-drafts/{id}/requirements` is asked, then it answers 200 with one item whose `dataRequirement.type` is `DiagnosticReport`, whose `mustSupport` holds `status` and `issued`, with a non-empty `label` and `neededFor`, `met` true and `note` null, and `checked` true.
2. Given a second calculation over a view of `Patient` is written in the same analysis, when the route is asked again, then a second item with type `Patient` is listed; given that calculation is deleted, then it is gone.
3. Given a draft with no analysis, then `items` is empty and `checked` is true.
4. Given a draft with an analysis and a report filled from it, then the list equals the list of the same draft without the report.
5. Given the draft's files are read, then `requirements.json` holds the same `label`, `neededFor` and `dataRequirement` of every item, in the same order, and no `met`.
6. Given another Organization asks the route for this draft, then 404 `draft_not_found`.
7. Given the Organization holds no resource of a type a requirement names (tests, with the checker's double), then that item answers `met` false with a `note`; given the data cannot be asked, then `checked` is false and no item is `met`.
8. The OpenAPI document lists `GetPlaybookDraftRequirements`.

## Constraints

- One check: `IRequirementsChecker` decides whether a requirement is met; no second way to ask the data. One rule for "the elements a view reads": the one the native playbooks' test already uses, moved where both can call it, not copied.
- The result must load with the existing `requirements.json` rules (`PlaybookFormat`): a type and paths of FHIR R4, no unknown extension.
- Organization scoping on every read; the checker's kept answers are per Organization as today.
- Logs carry the draft id, the analysis ids, counts and durations; never a label, a code, a view's text or anything read from a resource.
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Organization, playbook, Guide; never "chat", "tenant", "template", "import", "sync", "mapping".
- Tests that guard the rule live in `services/titration/Titration.Tests/Playbooks/` in classes whose names start with `PlaybookDraftRequirements` (the validation runs them by that name).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Working out code filters or "must have a value" paths from a view's `where`.
- The About view (ticket 02) and Publish (ticket 03).
- Changing `RequirementsChecker`, the native playbooks or their `requirements.json`.
- An MCP tool for the requirements.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- The OpenAPI document is updated for the route this ticket adds.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
