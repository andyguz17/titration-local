# Ticket 02 · The menu as drawn

Feature: `shell-frame` · Epic: `02-menu` · Size: M · Depends on: `02-menu/01-entries-and-routes`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` ("Scope", "Behaviour", "Components from `@helios/ui`")
- `/home/andres/Helios/titration/.claude/workflow/features/shell-frame/brief.md` ("Decisions from the briefing" 2, 5, 6)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 18, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Composition", "Checks")
- `docs/design/modules/00-shell/brief.md`, "Walkthrough and why" points 1 and 2, "Patterns fixed here"
- `docs/design/mockups/conversation-first/project/Main.dc.html`, `Artifact-Open.dc.html` (the rail), `Tasks.dc.html` (Tasks current)
- `apps/web/src/shell/AppSidebar.tsx` and `AppSidebar.test.tsx`, `Shell.tsx`, `shortcuts.ts`, `apps/web/src/stores/shell.ts`

## Requirement

The application's menu is the one `Main.dc.html` draws, built from the entries table with `@helios/ui` parts:

- Head: the brand and the Organization, as today.
- New conversation as the first action, with its "Ctrl N" hint as drawn, disabled.
- Search, Library, Playbooks: disabled. Tasks: live, with no count on it (the count moves to the bell, epic 03).
- Foot: Data, Admin, then the collapse control, as the artboard now draws it.
- The current entry is marked.
- Collapse menu turns the menu into the rail of icons, in the same order, with Expand menu at its foot; Ctrl B toggles; the choice persists across reloads, as today.
- A disabled entry is visible, dimmed with the disabled look the menu button already has, cannot be activated by mouse or keyboard, and is exposed as disabled to assistive technology. In the rail the disabled entries are shown as disabled icons.

No shortcut is installed for New conversation.

## Acceptance

1. The menu shows, top to bottom: "New conversation", "Search", "Library", "Playbooks", "Tasks", then at the foot "Data", "Admin" and the control "Collapse menu". No "Home", "Analyses", "Reports", "CDS Hooks", "Sources", "Transforms", "Monitoring", "View definitions", "SQL queries" or "SQL views" entry and no group label "Work", "Explore" or "Manage".
2. "New conversation", "Search", "Library" and "Playbooks" are disabled; pressing them changes neither the address nor the page. Pressing Ctrl N inside the application does not change the address.
3. "Tasks" opens `/tasks`, "Data" opens `/data/sources`, "Admin" opens `/admin/credentials`; each becomes the current entry.
4. The Tasks entry shows no number whatever the number of open tasks.
5. "Collapse menu" makes the menu a rail whose foot control is "Expand menu"; the rail survives a reload; "Expand menu" restores the full menu; Ctrl B toggles the same way.
6. In the dark theme the menu keeps its layout.

## Constraints

- Compose `@helios/ui` parts only; no hand-rolled markup and no restyling in the app (the ui skill's two greps return nothing).
- Labels exactly as in Acceptance 1; "Collapse menu" / "Expand menu" as the existing collapse button names them.
- `AppSidebar.test.tsx` is rewritten for the new menu (rule 20); the tests of the Tasks count on the entry are removed here.
- The dock, the selection bar and the palette stay mounted and untouched.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Recent (ticket 03). The top bar (epic 03). The rail appearing by itself on a page with an artifact.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
