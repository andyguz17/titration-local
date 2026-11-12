# Ticket 06 · Clinical draft commands

Feature: `analysis-workbook` · Epic: `01-analyses-service` · Size: S · Depends on: `01-analyses-service/04-analysis-read-and-create`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-workbook/brief.md`, Decisions 2 and 3, section Contract (`ClinicalDraft`)
- `services/titration/Titration.Application/Analyses/`, `Titration.Infrastructure/Analyses/`, `Titration.Api/Analyses/AnalysesEndpoints.cs`, `Titration.Domain/Analyses/`
- `docs/design/mockups/analysis/Workbook-Clinical.dc.html`

## Requirement

Two commands on a block that carries a clinical draft, each a handler named after the action, answering the whole `Analysis`:

- `ApproveClinicalDraft` (`POST /analyses/{id}/blocks/{blockId}/clinical-draft/approve`): clears the draft (`clinicalDraft` becomes null, the draft columns null), bumps `updatedAt`, logs one structured line with analysis id, block id and the approver name. The approver is the session user of the sample context ("Maya Okafor"); no role is checked (Decision 2).
- `RequestClinicalDraftChanges` (`POST .../clinical-draft/request-changes`): sets `state` to `changes-requested`, `requestedBy` to the session user and `requestedAt` to now; a second request keeps the state and refreshes `requestedAt`; bumps `updatedAt`; logs one line.
- Both answer 409 `no-clinical-draft` ("This block has no clinical draft") when `clinicalDraft` is null, 404 `analysis-not-found` or `block-not-found` otherwise.
- `clinicalDrafts` on the summary counts blocks whose `state` is `needs-review` or `changes-requested`.
- OpenAPI operations and README updated.

## Acceptance

1. Given the seeded block 1 (`needs-review`), when `request-changes`, then `clinicalDraft.state` is `changes-requested`, `requestedBy` "Maya Okafor", `requestedAt` within the last minute, `acceptedBy` still "Maya Okafor"; the summary's `clinicalDrafts` is still 1.
2. Given that, when `approve`, then `clinicalDraft` is null and `clinicalDrafts` is 0; `approve` again answers 409 `no-clinical-draft`; `request-changes` on block 2 answers 409.
3. Given a restart of the service, then the approval persisted.

## Constraints

- One handler per action; the state rule (needs-review or changes-requested may be approved; approved has no draft) lives in the Domain.
- No role check anywhere; no permission vocabulary in the code beyond the session user name.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A note, a task or a notification behind Request changes (Tasks; pending row 83).
- Creating a clinical draft (the Assistant's `request_review`, `analysis-assistant`).
- Any web change.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: Domain tests for the state rule; endpoint tests for 200, 409 and 404.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
