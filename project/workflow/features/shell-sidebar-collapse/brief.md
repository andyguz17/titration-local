# Shell: the left menu collapses to icons and expands again

Slug: `shell-sidebar-collapse` · Created: 2026-11-11 · Branch: `feat/shell-sidebar-collapse` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/shell-sidebar-collapse` · Slot: 1 · Issue: #100

## Request

`gh issues: 100` — "Shell: the left menu collapses to icons and expands again". The sidebar always takes its full width and eats space on wide pages. Wanted: two widths (expanded, and collapsed to icons with labels as tooltips and the Brand reduced to the orb), one control in the sidebar itself plus a keyboard shortcut, the choice persisted per person in local storage, and both states drawn on the Shell canvas first (light and dark). No change to the menu entries; the Assistant dock is untouched; no modal, no popover with content.

## Understanding

Most of the issue already exists on `main`: the sidebar collapses to a 76 px rail of icons with tooltips, the brand shrinks to the orb and the choice is remembered in local storage. What a person cannot do today is find the control: only a thin strip on the sidebar's edge toggles it, and there is no shortcut. When this is done, the foot of the menu has one visible control ("Collapse menu", or the icon alone with the tooltip "Expand menu" when collapsed), Ctrl/⌘ B does the same outside text fields, and nothing else ever changes the menu's width: no page forces it and nothing collapses by itself. The Shell canvas draws the four states and the brief records the decisions.

## Scope

In:
- The Shell canvas (v17) draws the control at the foot of the sidebar in four artboards: expanded and collapsed, light and dark; the Shortcuts artboard lists the new shortcut.
- The Shell brief, the design system page and the artboard contract say what was decided; the automatic-collapse rule is retired.
- `@helios/ui` has the foot control as a library part, with stories and tests.
- The web app shows the control, drops the edge strip as a control, binds Ctrl/⌘ B outside text fields, lists it under `?`, and no longer forces the rail on New source.
- `ROADMAP.md` gets the feature's line.

Out:
- Any behaviour for narrow windows (no breakpoint, drawer or automatic collapse): Andy decided the menu changes only through the control or the shortcut; pending row 187 tracks the missing small-width design.
- Regenerating the other modules' canvases with the new sidebar foot: pending row 188.
- Menu entries, their order and groups; the Assistant dock and its width; the Notifications artboard (S5, phase 2, its sidebar is static and not revised).
- Changing where the choice is stored: it stays in `titration.shell` in local storage.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Which key collapses and expands the menu? | Ctrl/⌘ B, only when the focus is not in a text field; inside the report editor it stays bold | The combination people already know; writing in an editor is the minority case (Andy, 2026-11-11) |
| 2 | Where does the visible control sit? | At the foot of the sidebar, in both widths | It stays in the same corner in both states and leaves the brand alone (proposal canvas, option A; option B next to the brand dropped) |
| 3 | How is it drawn expanded? | A hairline, then one quiet row: panel icon and "Collapse menu"; no key cap in view | The first draft with the key cap in the row looked cramped; the icon-only variant was dropped for having no visible name (Andy chose A1b) |
| 4 | How is it drawn collapsed? | The same hairline, then the panel icon alone in a 48 px square; tooltip "Expand menu" with the key caps | Same control, same corner (Andy chose A2); the hairline is kept in both widths so they read the same (analyst) |
| 5 | Does the menu ever collapse by itself (inside an analysis, with the Assistant open at 1440)? | No. The written rule is retired | Predictable; a remembered choice and an automatic one contradict each other |
| 6 | What does the control do on a page that forces the rail (New source)? | No page forces the rail any more; the mechanism is removed | "Adding this kind of rule is unnecessary complexity; it collapses or opens only with the shortcut or the button" (Andy) |
| 7 | Does the edge strip keep toggling? | No; the app stops rendering it | One place to do it, consequence of decision 6 (stated to Andy, not objected) |
| 8 | Narrow windows? | Nothing automatic; out of scope | Same principle; pending row 187 |
| 9 | Copy | "Collapse menu" / "Expand menu"; shortcut list label "Collapse or expand the menu" | "Menu" is the plain word for non-technical people (analyst's choice, shown on the canvas, accepted) |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/design/mockups/shell/` | Generator, two new artboards, the control in every generated sidebar | `.agents/skills/mockup-artboards/SKILL.md`, `.agents/skills/refine-canvas/SKILL.md`, `docs/design/mockups/artboard-contract.md`, `/home/andres/Helios/titration/.claude/workflow/features/shell-sidebar-collapse/proposal.py` |
| `docs/design/` | Shell brief (walkthrough, shortcuts, artboards table, Decision log), `01-design-system.md` (Layout grid), `03-artifacts.md` (Shell row) | `.agents/skills/design-brief/SKILL.md`, `docs/design/modules/00-shell/brief.md` |
| `packages/ui` | The foot control as a part of the Sidebar family; stories, tests, reference screens | `.agents/skills/ui/SKILL.md`, `packages/ui/src/components/sidebar/sidebar.tsx`, `sidebar.stories.tsx`, `sidebar.test.tsx`, `packages/ui/src/screens/shell-shell-dark-rail.screen.tsx` |
| `apps/web` | Sidebar composition, shortcut, shortcut list, removal of the forced rail | `docs/decisions/0013-web-app-architecture.md`, `apps/web/src/shell/AppSidebar.tsx`, `shortcuts.ts`, `shortcut-list.ts`, `platform.ts`, `Shell.tsx`, `useRailSidebar.ts`, `apps/web/src/stores/shell.ts`, `apps/web/src/pages/sources/NewSource.tsx` |
| `ROADMAP.md` | One line for the feature ("How this document is kept") | `ROADMAP.md` |

CI area: `web` only (`pnpm turbo run check build test --filter=@titration/web --filter=@helios/ui --filter=titration-mvp`); the artboard check (`python3 -I docs/design/mockups/check_dc.py docs/design/mockups/shell`) is local.

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-design` | The Shell canvas and its documents draw and record the control in four states | 2 |
| `02-control-and-shortcut` | In the app, the menu collapses and expands with the foot control or Ctrl/⌘ B, and with nothing else | 2 |

## Design gaps recorded

Decided with Andy on the proposal canvas "Shell · proposal 2026-11-11" (`https://claude.ai/artifact/KsUj71K1yKJbrz1YhVbCJ8`, temporary, deleted by ticket `01-design/02-publish-canvas`); the confirmed list is decisions 2 to 4 and 9 above, and `proposal.py` in this folder draws exactly that.

Rows added to `docs/design/05-pending.md` (commit `ebf2a172` on the branch):
- 187: the Shell has no layout below desktop widths.
- 188: the other modules' canvases draw the sidebar without the foot control until their next regeneration.

Stale texts found and fixed inside ticket `01-design/01-brief-and-artboards`: the Shell brief's walkthrough still lists Work / Operate / Manage, and the generator's menu says "Mappings" where the product says "Transforms" (pending row 48).

## Open questions

None. The briefing does not end with open questions.
