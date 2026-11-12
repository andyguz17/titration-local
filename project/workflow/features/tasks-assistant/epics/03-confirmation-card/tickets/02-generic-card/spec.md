# Ticket 02 · The confirmation card draws what the Assistant sends

Feature: `tasks-assistant` · Epic: `03-confirmation-card` · Size: M · Depends on: `03-confirmation-card/01-confirmation-presentation`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/brief.md` (decisions and "Contract"), decisions 3 and 6
- `docs/design/mockups/tasks/Assistant-Tasks.dc.html` (T9: the card only; the page sentence is removed, pending row 195)
- `packages/ui/src/components/proposal/proposal.tsx` and `proposal.stories.tsx` (story `Tasks`); the Plan card parts the web composes
- `apps/web/src/shell/AssistantConfirmation.tsx`, `stores/assistant.ts`, `stores/assistant.turns.ts`, `stores/assistant.plan.ts`, `services/assistant/assistant.contract.ts`; the tests next to them
- Build `@helios/ui` before checking in the browser: the web imports `packages/ui/dist`

## Requirement

The one confirmation card of the Conversation draws the presentation when the confirmation carries one: the icon of its kind (`tasks`: the list-checks icon of the `Tasks` story; an unknown kind: the Plan's icon), the title, one row per step with its text and its detail on a second line, and the Accept button with the given label. Reject, asking for changes from the composer, the waiting state, the check each row gets as its step is done and the count of done rows behave as on a Plan. A confirmation without a presentation looks exactly as today. The task rows of the `Tasks` story become what the card renders (a library part, not inline markup in the app), and a story shows the card with a presentation.

## Acceptance

1. Notes with four tasks produce one card whose title contains "4 tasks", four rows each with a line and a detail containing "for Maya Okafor", and a button named exactly "Accept 4 tasks"; none of the tasks exists yet.
2. Typing a change ("Drop the …") leaves one waiting card with three rows and "Accept 3 tasks".
3. After Accept the rows get their checks, the Assistant's answer says the tasks were created, and the three tasks exist with origin `assistant`.
4. Reject closes the card and creates nothing.
5. An explicit typo fix on one task changes the line with no card; "move all … to <date>" shows a card with one row per task and a button whose name begins "Accept" and contains "change"; the dates change only after Accept.
6. A Plan of Analysis without a presentation renders as before (existing tests pass unchanged).

## Constraints

- No second card component: the same component with data. No modal.
- Library parts only; no hex colours.
- No cap on the number of rows.
- Words (rule 9): Assistant, Conversation, Plan, Organization; never "chat", "tenant"; "Task" only for people's tasks.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A sentence on the Tasks page.
- Editing rows inside the card: changes are asked in words.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
