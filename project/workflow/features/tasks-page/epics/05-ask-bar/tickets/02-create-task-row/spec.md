# Ticket 02 · The "Create a task" row

Feature: `tasks-page` · Epic: `05-ask-bar` · Size: S · Depends on: `05-ask-bar/01-palette-query-rows`, `03-create-and-edit/01-new-task-form`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- The artboard `Ask-Bar-Task` in `docs/design/mockups/tasks/`
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-page/brief.md` (decisions 3, 9; "Contract", row `CreateTask`)
- The palette contribution of ticket 01; `apps/web/src/shell/currentPage.ts`; `apps/web/src/services/tasks/`, `apps/web/src/stores/tasks`; the New task form of `03-create-and-edit/01` (its starting line and About)

## Requirement

The Tasks module contributes one palette source. When the typed text begins with `task:` (any letter case, spaces allowed after the colon) and has text after it, the palette shows:

- the group "Create a task" with one row: the text after the prefix with its first letter in upper case as the title, and under it "about **<name>**, the <kind> that is open" for a thing (an analysis, a transform, a source…) or "about **<page>**, the page that is open" for a page; key hint Enter;
- under "Or": the row "Open it in Tasks first, to change it" with the key hint Tab, and the row "Do it with the assistant" disabled with the hint ⌘Enter;
- footer hints: Enter create, Tab edit first, ⌘Enter with the assistant (disabled), Esc close. On Windows and Linux the modifier reads Ctrl.

Enter sends `CreateTask` with the title as the line, origin `ask-bar` with the open page's or thing's name, and a reference to what is open (`kind`, `label`, `href` the current in-app address, `id` when it is a thing); then the palette closes and Tasks opens on the new task (`/tasks?task=<id>`), the counts updated. Tab closes the palette and opens `/tasks/new` with the line and About filled in and creates nothing; a task created from that form is created by hand (origin `by-hand`). If the request fails the palette stays open with the text and shows the failure in the row's second line.

With `task:` and nothing after it, the palette shows nothing of this group. With the session unable to create (no such case exists today) nothing is added.

## Acceptance

1. On Reports, "task: check the Q3 number" in the Ask bar shows the heading "Create a task", the row "Check the Q3 number" with "about Reports, the page that is open", the row "Open it in Tasks first, to change it", and a disabled "Do it with the assistant".
2. Enter opens Tasks on a new task titled "Check the Q3 number": For "Maya Okafor", From "From the Ask bar · Reports", About "Reports" with Open leading to `/reports`; the to-do count grew by one.
3. On an analysis page the second line names that analysis as "the analysis that is open", and the created task's About is that analysis.
4. Tab opens `/tasks/new` with What to do holding the title and About closed on the open thing; nothing is created until Create.
5. "TASK:  write it up" works the same; "task:" alone shows no "Create a task" group.
6. The disabled row cannot be run with the pointer or the keyboard.

## Constraints

- The row is drawn with the palette's own parts; the Tasks module owns only its source.
- Vocabulary: "Assistant", never "chat"; "Task" only for people.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- ⌘Enter and anything the Assistant does with a task.
- Other prefixes.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
