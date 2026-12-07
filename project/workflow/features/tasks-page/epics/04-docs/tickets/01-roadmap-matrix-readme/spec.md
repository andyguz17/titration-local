# Ticket 01 · ROADMAP, the manual testing matrix and the READMEs

Feature: `tasks-page` · Epic: `04-docs` · Size: S · Depends on: `01-task-passage/02-assistant-tools-passage`, `02-task-list/02-task-rows`, `03-task-detail/04-open-at-this-passage`

Worktree: `/home/andres/Helios/titration/.claude/worktrees/tasks-page` (branch `feat/tasks-page`). Paths below are relative to it.

## Read first

- `AGENTS.md` (rules 3, 4, 8, 9, 13)
- `docs/modules/07-tasks/tasks-page/brief.md`
- `docs/modules/07-tasks/README.md`
- `docs/design/modules/07-tasks/brief.md` (Decision log 2026-11-23)
- `ROADMAP.md` (line 7 "Last updated", the banner of 2026-11-20, "**Tasks**" under Shipped, the Tasks row under Now that links `tasks-assistant/brief.md`, "3 · Tasks" under Next)
- `docs/testing/MANUAL_TESTING_MATRIX.md` (its rule at the top, rows T8 and T9 of the index, "What is built today", "T9" by hand and with the Assistant, the dated changelog)
- `docs/design/05-pending.md` rows 229, 233, 239 to 241
- `apps/web/README.md`, `packages/ui/README.md`, `services/titration/README.md`, `services/mcp/README.md`

## Requirement

Bring the documents in line with what this feature built. `ROADMAP.md`: a new entry in "Last updated"; under Shipped › Tasks the line of the Tasks page says what the page is now (the head of a list page, rows with the person and the date and the state, Details, Where it comes from with the quoted passage and Open at this passage; Open, In progress and Done; creating and editing by hand) with today's date and this feature's pull request left as `feat/tasks-page` for the committer to replace; the Tasks row that links the missing `docs/modules/07-tasks/tasks-assistant/brief.md` is reconciled with git history (if `feat/tasks-assistant` was merged, the line moves to Shipped with its pull request; otherwise it stays without the dead link); feature names follow `docs/modules/07-tasks/README.md` (`tasks-from-report`, `tasks-from-conversation`). `docs/testing/MANUAL_TESTING_MATRIX.md`: procedure T9 by hand is rewritten for the page as built (no Mine or Team step; steps for the head, a row, Details, the three states, Where it comes from with and without a quote, Open at this passage, Edit, a note); the index rows and "What is built today" use the current feature names; a dated line in its changelog. READMEs: whatever a ticket of this feature left stale.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `ROADMAP.md` contains no link to `tasks-assistant/brief.md` and no `tasks-in-report`.
2. `ROADMAP.md` has an entry dated 2026-11-23 or later in "Last updated" that names the Tasks page, and its Shipped › Tasks line mentions "Where it comes from".
3. The matrix's T9 mentions "Where it comes from", "Open at this passage" and "In progress", and no T9 step mentions "Team" or "Mine".
4. The matrix does not name `tasks-in-report`; its changelog has a line for this change.
5. No document says "Do it with the assistant" for the Tasks page.

## Constraints

- Edit in place, no copies (AGENTS.md rule 4); English; one place for each thing: link instead of repeating.
- Do not rewrite the roadmap's Now, Next and Later for other modules (pending row 230 owns that).
- The status `built (#PR)` of the feature brief and the module README is written by the committer, not here.
- English in every file; vocabulary of AGENTS.md rule 9 (the Assistant, a Conversation; never "chat").
- Find every caller, consumer and test of what you touch (AGENTS.md rule 2) and list what you checked in the report.
- Tests only for what AGENTS.md rule 20 lists; a test that the change contradicts changes or goes in this ticket.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- Never start, stop or kill a stack; never commit the port shift. Ports of this feature: web 5374, titration 5362, catalog 6206.

## Out of scope

- Any code.
- Closing pending rows other than by the lines this feature settles.

## Definition of done

- Every link written resolves to a file that exists.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
