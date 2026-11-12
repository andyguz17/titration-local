# Ticket 02 · Permission guard

Feature: `analysis-workbook` · Epic: `07-clinical-and-dark` · Size: S · Depends on: `03-editor/05-add-delete-move`, `02-library/03-folders-and-states`, `07-clinical-and-dark/01-clinical-draft-review`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-workbook/brief.md`, Decision 2; `docs/design/05-pending.md` row 87
- `docs/decisions/0013-web-app-architecture.md` (where shell-level helpers live), `apps/web/src/stores/session.ts`, `apps/web/src/shell/`
- `apps/web/src/pages/analyses/` (every action button of the library, New analysis, the Editor, the Document)

## Requirement

One place for permissions, so roles can arrive later without touching the pages:

- `apps/web/src/shell/permissions.ts` exports the union type `Action` listing the actions of this feature (`analyses.create`, `analyses.move`, `folders.create`, `blocks.add`, `blocks.delete`, `blocks.move`, `blocks.setInDocument`, `blocks.editCode`, `clinicalDraft.approve`, `clinicalDraft.requestChanges`) and the function `can(action: Action): boolean`, which reads the session store and answers `true` for every action today; the file's header comment states that roles and the identity provider are not defined yet (pending row 87) and that this is the only place to change when they are.
- Every action control of the analyses pages (New analysis, New folder, Move to…, Add block after, Delete, Move up and down, Add to and Remove from document, the code editor's editability, Request changes, Approve) is rendered only when `can(...)` answers true; the design system's rule is absent, not disabled, for actions a role lacks.
- A unit test proves that every action answers true today and that a control disappears when `can` is mocked to false (one example per page).

## Acceptance

1. Given `pnpm --filter @titration/web test`, then `shell/permissions.test.ts` passes and a page test per page proves a control disappears when `can` answers false.
2. Given the running app, then nothing changed visibly: every control is present.
3. Given `grep -rn "can(" apps/web/src/pages/analyses/`, then at least ten uses, one per action listed.

## Constraints

- No role, no user id in the guard's signature beyond what the session store already holds; no UI to switch roles (Decision 2).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any backend check; any role definition; hiding sidebar entries.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
