# Ticket 02 · The bell counts open tasks and opens Tasks

Feature: `shell-frame` · Epic: `03-top-bar-and-bell` · Size: S · Depends on: `01-ui-frame-parts/02-bell`, `03-top-bar-and-bell/01-top-bar`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` ("Behaviour", "Contracts and data", scenarios S2 and S3)
- `/home/andres/Helios/titration/.claude/workflow/features/shell-frame/brief.md` ("Givens": scope of the count, the bell's wording)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Composition")
- `docs/design/mockups/conversation-first/project/Tasks.dc.html` (the bell in the top bar)
- `docs/design/05-pending.md` rows 216, 234 and 238
- `apps/web/src/shell/AppTopbar.tsx`, `AppSidebar.tsx` (where the count is read today), `apps/web/src/stores/tasks.ts` (`toDo`, `loadToDo`), `apps/web/src/services/tasks/index.ts`

## Requirement

The top bar shows the bell before the theme toggle. Its number is the count of open tasks of the Organization that the Tasks list already reports (`toDo` of `GET /tasks?status=open`), the same number the Tasks entry of the menu showed until now. With zero, or before the count is known, or when it cannot be read, the bell shows no number. Pressing the bell opens Tasks.

The count is read when the frame loads and when the Organization changes, and it follows the tasks the application changes: creating a task or finishing one from the Tasks page updates the bell without a reload.

Accessible name: "N to do, opens Tasks" with a count (for example "2 to do, opens Tasks"), "Tasks" without one.

## Acceptance

1. With two open tasks the bell shows "2" and its accessible name is "2 to do, opens Tasks".
2. With no open task the bell shows no number and its accessible name is "Tasks".
3. Pressing the bell opens `/tasks`; the Tasks entry of the menu becomes current.
4. After a task is created on the Tasks page the bell's number grows by one without a reload; after a task is finished it drops by one.
5. The bell is in the top bar on every page, before the theme toggle, in light and dark.

## Constraints

- Use the bell from `@helios/ui` (ticket `01-ui-frame-parts/02-bell`) and the existing task count; no notifications service, no new endpoint, no second request for the same number.
- The bell is a link to Tasks, never a popover or a list.
- The number is not filtered by person and does not mean "new" (pending rows 234 and 238); do not invent a read or unread state.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Notifications other than tasks, email (row 216). Any change to the Tasks page or the tasks service.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
