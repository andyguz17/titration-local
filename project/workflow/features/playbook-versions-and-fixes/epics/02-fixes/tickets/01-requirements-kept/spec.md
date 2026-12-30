# Ticket 01 · Requirement answers kept

Feature: `playbook-versions-and-fixes` · Epic: `02-fixes` · Size: M · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/brief.md` (decision 15, "What was found": Requirements, Playbooks page)
- `AGENTS.md` (rules 2, 11, 12, 13, 20), `.agents/skills/backend/SKILL.md`, `.agents/skills/ui/SKILL.md`
- `docs/design/modules/12-playbooks/brief.md`, "Patterns fixed here" (requirements are checked against the Organization's data; Install checks again)
- `services/titration/Titration.Application/Playbooks/RequirementsChecker.cs`, `IRequirementsChecker.cs` and its five callers: `ListPlaybooks/ListPlaybooksHandler.cs`, `GetPlaybook/GetPlaybookHandler.cs`, `InstallPlaybook/InstallPlaybookHandler.cs`, `Drafts/PublishPlaybookDraft/PublishPlaybookDraftHandler.cs`, `Drafts/GetPlaybookDraftRequirements/GetPlaybookDraftRequirementsHandler.cs`
- `services/titration/Titration.Application/Analyses/GetDataProfile/DataProfileKeeper.cs` (the pattern: the kept answer at once, the refresh behind, a caller that gives up does not stop the work), `Analyses/IDataReceipts.cs`, `Analyses/AnalysesOptions.cs`
- `services/titration/Titration.Tests/Playbooks/RequirementsCheckerTests.cs`, `InstallPlaybookQueriesTests.cs`
- `apps/web/src/pages/playbooks/PlaybooksPage.tsx`, `PlaybooksStates.tsx`, `apps/web/src/stores/playbooks.ts`, `apps/web/src/stores/playbook-draft.ts` (`loadList`), `apps/web/src/shell/PlaybooksPage.test.tsx`

## Requirement

Today an answer is kept for `Analyses:DataProfileMinutes` (15); past that, opening Playbooks checks every requirement of every playbook again, one after another, and the person waits (18 s measured). The Playbooks page also empties its list every time it is entered.

**Service.** The answer to "does this Organization's data meet this requirement" is kept per Organization and requirement with no time limit. It is replaced only when HIE reports a receipt newer than the answer, or when a fresh check is asked.

1. A kept answer is given at once. The caller never waits for the data source when an answer is kept.
2. When HIE reports a receipt newer than a kept answer, the caller still gets the kept answer at once and the requirement is checked again behind; the next caller after that check ends gets the new answer. When HIE cannot say, the kept answer stands.
3. Nothing kept yet: the caller waits for the check, as today.
4. At most one check per Organization and requirement runs at a time; callers that arrive meanwhile share it. A caller that gives up stops waiting and does not stop the check: its answer is kept.
5. A check that could not be asked (`Unchecked`) is never kept as an answer, and is not asked again on every call: for a short configured time (seconds), calls that are not fresh get `Unchecked` at once.
6. A fresh check (`fresh: true`: Install, and Check again through `GET /playbooks?fresh=true`) always asks the data, waits for it and replaces the kept answer. It ignores rule 5.
7. `GET /playbooks` checks each distinct requirement of the catalog once per call, several at a time up to a configured bound, not one playbook after another. The order and content of the answer do not change.
8. HIE is asked for its newest receipt at most once per call, and only when a kept answer needs it (as today).

**Web.** Entering Playbooks shows the list the page last had for the same Organization (playbooks and drafts) while it reads again, and replaces it when the read ends. The loading lines show only when the page holds no list. A read that fails shows the failure state as today. Filter, search, "Installed just now" and the notices of a visit start clean on entry, as today. Nothing of another Organization is ever shown.

## Acceptance

1. Given a kept answer and no newer receipt, when the clock moves a day, then a check that is not fresh answers without asking the data source.
2. Given a kept answer and a newer receipt, when a check that is not fresh is asked, then it answers the kept state without waiting and the data source is asked once behind; after that the new state is answered.
3. Given a check in flight, when a second caller asks the same requirement, then the data source is asked once; when the first caller cancels, the second still gets the answer and the answer is kept.
4. Given a data source that fails, when two checks that are not fresh follow each other inside the configured time, then the data source is asked once and both answer `Unchecked`; a fresh check asks it again.
5. Given two playbooks that share a requirement, when the list is asked with nothing kept, then that requirement is checked once.
6. One Organization never gets the answer kept for another.
7. Given the Playbooks page showed its rows, when the person leaves and comes back, then the rows are on screen at once, with no `Loading playbooks` in between.
8. Two consecutive `GET /playbooks` on the stack: the second answers in under 1 s; `GET /playbooks?fresh=true` answers 200 with the same playbooks.

## Constraints

- `IRequirementsChecker` stays the only place that decides a requirement; its callers keep their `fresh` values.
- Tests use the injected `TimeProvider` and gates the test controls; no wall-clock bound, no sleep (repo rule on deterministic tests).
- New settings are typed options with validation; `Analyses:DataProfileMinutes` no longer limits requirement answers and keeps its other uses.
- Logs keep `playbooks.requirement_check` with the Organization and the resource type; a check behind logs the same line. Nothing read from a resource, no label, no code.
- No new copy on the page; no modal, no card. The web test of acceptance 7 lives in `apps/web/src/shell/PlaybooksPage.test.tsx` and is named "shows the list it last had while it reads again"; the service tests stay in `RequirementsCheckerTests`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Keeping answers across a restart of the service, or checking inside the FHIR server (pending row 275).
- The detail of a playbook on the right, the drafts endpoint, the Start page.
- What a requirement means or how it is decided (`Decide`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (the test that an answer ages out after the configured minutes changes with the rule).
- `pnpm --filter @titration/titration check` and `test`, `pnpm --filter @titration/web check` and `test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; the summary comment of `RequirementsChecker` tells the new rule.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
