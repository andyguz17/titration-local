# Ticket 05 · Loading, the service out of reach, and a task that does not exist

Feature: `tasks-page` · Epic: `02-tasks-page` · Size: S · Depends on: `02-tasks-page/04-task-detail`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- The artboards `Loading` and `Error` in `docs/design/mockups/tasks/`; `docs/design/modules/07-tasks/brief.md`, section "States"
- How the other pages do it: `apps/web/src/pages/transforms/WorkbenchNotice.tsx`, `apps/web/src/pages/analyses/LibraryNotice.tsx`, `apps/web/src/pages/analyses/AnalysesLanding.states.test.tsx`
- `apps/web/src/pages/tasks/` and `apps/web/src/stores/tasks` as the earlier tickets left them

## Requirement

The same page in every state:

- Loading: the head, the views line and the filter render at once (the filter without counts, the search disabled, the summary as a skeleton); skeleton rows in the list and skeleton facts in the detail while a task loads. No shimmer. New task and Ask to add under the list are absent until the list is known.
- The list cannot be loaded (the service answers an error or cannot be reached): the head, the views line and the filter stay; in the list an inline notice "Could not load tasks." with Retry; the summary is blank; the right side is empty. Retry loads again and, when the service is back, fills the list without a page reload.
- The task cannot be loaded while the list can: the inline notice "Could not load this task." with Retry on the right; the list stays usable.
- The address names a task that does not exist (404 `task-not-found`): the right side says "This task does not exist." with a link "All tasks" to `/tasks`; the list stays.

## Acceptance

1. While the list request is pending, the head, Mine | Team and the filter are visible and the list shows skeleton rows, no "Nothing for you right now".
2. With the list request failing, the list shows "Could not load tasks." and Retry; the head, Mine | Team and the filter are still there.
3. When the request succeeds again, Retry fills the list with no reload of the page.
4. With a task request failing with a server error, the right side shows "Could not load this task." and Retry while the list shows its rows.
5. `/tasks?task=no-such-task` shows "This task does not exist." and "All tasks"; the link leads to `/tasks`.

## Constraints

- The same layout in every state (ui skill); library parts only; no toast, no modal.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Failures of commands (create, status, note, update): each is handled in its own ticket.
- Offline detection, automatic retry.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (a states test for the page, as Analyses has).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
