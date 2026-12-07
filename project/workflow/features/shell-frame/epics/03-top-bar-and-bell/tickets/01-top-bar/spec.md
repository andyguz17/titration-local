# Ticket 01 · The top bar as drawn

Feature: `shell-frame` · Epic: `03-top-bar-and-bell` · Size: S · Depends on: `01-ui-frame-parts/01-topbar-title`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` ("Behaviour", The top bar)
- `/home/andres/Helios/titration/.claude/workflow/features/shell-frame/brief.md` ("Decisions from the briefing" 3)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Composition", "Checks")
- `docs/design/modules/00-shell/brief.md`, "Walkthrough and why" point 3, "Deliberately hidden"
- `docs/design/mockups/conversation-first/project/Main.dc.html`, `Tasks.dc.html` (the top bar)
- `apps/web/src/shell/AppTopbar.tsx`, `UserMenu.tsx`, `Shell.tsx` and their tests; `apps/web/README.md`

## Requirement

The application's top bar follows the artboard: the title area at the left, and at the right the theme toggle and the avatar with its menu, as today. The Ask field, which opened the palette, is removed from the top bar.

The title area is empty on every page of this feature: the pages that exist have their own head, and the title of a conversation arrives with the Conversation page. The frame passes the title through one place so a page can provide it later.

The Assistant dock, the selection bar, the palette and their shortcuts (Ctrl K, Ctrl J, Ctrl I, `?`, the go-to keys) keep working exactly as today; they only lose the field that was their visible entry. The avatar's menu is unchanged.

## Acceptance

1. On `/tasks`, `/data/sources` and `/analyses` the top bar has no Ask field: no text input, and no control named "Ask" or "Search", inside it.
2. The top bar shows no title text on those pages.
3. The theme toggle and the avatar are at the right of the top bar and work as before: the toggle switches light and dark and the choice persists across a reload; the avatar opens its menu.
4. Ctrl J still opens and closes the Assistant panel and Ctrl K still opens the palette.

## Constraints

- Compose `@helios/ui` parts only (the top bar with its title slot from `01-ui-frame-parts/01-topbar-title`); no hand-rolled markup.
- The top bar holds no action of the page ("Patterns fixed here").
- Tests that assert the Ask field in the top bar are changed or removed here (rule 20). `apps/web/README.md` no longer describes the Ask field in the top bar (rule 13).
- Do not remove the palette, the dock, the selection bar or any shortcut.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The bell (ticket 02). A title for any page. Retiring the dock or the palette (`conversation-page`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
