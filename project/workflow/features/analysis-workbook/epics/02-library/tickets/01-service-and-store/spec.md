# Ticket 01 · Analyses service layer and store

Feature: `analysis-workbook` · Epic: `02-library` · Size: M · Depends on: `01-analyses-service/03-library-handlers`, `01-analyses-service/04-analysis-read-and-create`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/0013-web-app-architecture.md`, `docs/decisions/0015-openapi-contract-titration-web.md`, `apps/web/README.md`
- `apps/web/src/services/http/`, `apps/web/src/services/home/index.ts`, `apps/web/src/services/titration/index.ts` and `contract.test.ts`, `apps/web/src/stores/home.ts` and `home.test.ts`, `apps/web/src/shell/boundary.test.ts`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-workbook/brief.md`, section Contract

## Requirement

The web's typed access to the Analyses endpoints and the store the pages read:

- `apps/web/src/services/analyses/index.ts`: one function per operation of the Contract, named after it in camelCase (`listFolders`, `createFolder`, `listAnalysesInFolder`, `moveAnalysis`, `createAnalysisFromTemplate`, `createAnalysisFromData`, `getAnalysis`, `addBlock`, `deleteBlock`, `moveBlock`, `setBlockInDocument`, `approveClinicalDraft`, `requestClinicalDraftChanges`, `listViews`, `getViewSampleRows`), over `titrationHttp`, no React, types imported as named aliases from `services/titration/` (added there: `Folder`, `AnalysisSummary`, `Analysis`, `Block`, `Output`, `ClinicalDraft`, `View`, `Column`, `BlockType`, `Lifecycle`). Creating calls generate an `Idempotency-Key` per call (`crypto.randomUUID()`) and send it; a caller may pass one to retry.
- `apps/web/src/stores/analyses.ts` (zustand, not persisted): the library part in this ticket: `folders` and `analyses` sections each with `{ status: idle | loading | ready | error, data, error }` like the home store, `selectedFolderId` (default the first folder with analyses after Unsorted, else `unsorted`), `search` text, `loadFolders()`, `selectFolder(id)` (loads its analyses), `createFolder(name)`, `moveAnalysis(id, folderId)` (refreshes both sections), `retry()`. The open-analysis part (the Editor) arrives with epic 03 in the same store file. Errors keep the message and a flag `unavailable` when the service answered 503 or the request failed to connect.
- Logging of failures through the HTTP client's existing path; no console noise.

## Acceptance

1. Given the service, when `listFolders()` runs, then it answers the typed items; `createFolder("Quality")` sends the `Idempotency-Key` header and answers the folder; the boundary test still passes (services without React, pages never import services).
2. Given the store, when `loadFolders()` resolves, then `folders.status` is `ready` and `selectedFolderId` is the first non-Unsorted folder with analyses (Antimicrobial stewardship with the seed); `selectFolder(id)` loads `analyses` for it; a 503 sets `status` `error` with `unavailable` true.
3. Given `pnpm --filter @titration/web check`, then the generated types contain the Analyses schemas and the code compiles.

## Constraints

- Pages never import services; data flows page → store → service (ADR 0013, `boundary.test.ts`).
- Names: Organization, Conversation, Assistant, data as of (rule 9) in any text.
- No new dependency.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any page or component.
- The open-analysis part of the store (epic 03).
- Persisting anything in the browser.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: `services/analyses/index.test.ts` with a mocked fetch (paths, header, unwrapping); `stores/analyses.test.ts` for the states, the default folder and the 503 flag.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
