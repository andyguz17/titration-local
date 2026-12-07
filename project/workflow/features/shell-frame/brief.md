# The frame of the conversation-first product

Slug: `shell-frame` · Created: 2026-11-20 · Branch: `feat/shell-frame` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/shell-frame` · Slot: 1

## Request

`/analyze shell-frame`: plan the feature `docs/modules/00-shell/shell-frame/brief.md` (Shell, conversation-first design, extracted in PR #337).

## Understanding

A person opens Titration and sees the new frame: the menu of the conversation-first product, the top bar with a bell that counts the open tasks and opens Tasks, the theme toggle and the avatar. Everything the new menu draws whose functionality does not exist yet is painted and disabled; nothing is wired to a stand-in. The pages of the earlier design keep working at their addresses until the module that replaces each one removes it. The parts no page uses yet (the title in the top bar, the split between conversation and artifact) are built in `@helios/ui` and seen in its catalog.

## Scope

In:
- The menu in the artboard's order: New conversation, Search, Library, Playbooks, Tasks, Recent with See all, and Data, Admin and the collapse control at the foot.
- New conversation (with its Ctrl N hint, as drawn), Search, Library, Playbooks, See all and the Recent rows are visible and disabled.
- Tasks opens Tasks; Data opens Sources and is the current entry on Sources, Transforms and Monitoring; Admin opens Credentials.
- Recent lists the five newest conversations of the Organization by title.
- The collapse control at the foot of the menu and Ctrl B, as in the earlier Shell; the rail with Expand menu at its foot; the choice persists.
- The top bar: an empty title area, then the bell, the theme toggle and the avatar. The Ask field leaves the top bar.
- The bell shows the number of open tasks of the Organization and opens Tasks; no number when there is none. The count leaves the Tasks entry of the menu.
- Four additions to `@helios/ui`, each with stories and the fidelity check in light and dark: the top bar's title, the bell, the Recent section of the menu, the split container.
- ADR 0013 amended in place for the new entries; `apps/web/README.md` updated; the tests of the earlier menu changed or removed.

Out:
- Enabling New conversation and installing its shortcut, opening and marking a recent conversation, the title of a conversation in the top bar, retiring the Assistant dock, its tabs, the palette, their shortcuts and Home: `conversation-page`.
- Enabling See all: `conversations-page`.
- The first page that uses the split, and the rail that appears by itself on such a page: `analysis-artifact`.
- Enabling Search (pending row 212), Library and Playbooks: their modules.
- Drawn states of Recent with nothing to list (row 214), a dark artboard (row 211), phone and tablet widths (row 215), a menu entry for Transforms and Monitoring (row 205).
- Any change to a service. Removing any page of the earlier design.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | What happens to Home, Analyses, Reports, CDS Hooks and the Explore pages, which the new menu does not draw? | They leave the menu and keep working at their addresses and through existing links. The module that replaces each one deletes it. | Keeping them costs nothing; deleting them now would leave the product without analyses and reports and break task links. |
| 2 | What do New conversation and a Recent row do before the Conversation page exists? | Nothing: they are painted disabled. So are Search, Library, Playbooks and See all. The feature that makes each real enables it. | Owner's rule: the product never lies; no stand-in wiring to the old dock. |
| 3 | How is the old Assistant dock reached once the top bar has no Ask field? | The top bar follows the artboard; the Ask field is removed. The dock, the palette and their shortcuts are not touched and lose their visible entry; Conversation retires them. | Same rule; simplest. |
| 4 | What does Recent show with no conversations, while loading or when it cannot be read? | The Recent label and the disabled See all, no rows, no new copy. The existing "Reconnecting to the Assistant…" bar already tells when the Assistant is unreachable. | Nothing undrawn is built (rule 10); row 214 stays open. |
| 5 | What does Data open? | Sources. Transforms and Monitoring stay reachable by address. The owner wants a way to reach them from the menu when the data modules are adapted (noted on row 205). | The artboard draws one entry; a sub-menu is not designed. |
| 6 | Does the full menu keep the control to collapse it? | Yes, at the foot below Data and Admin, with Ctrl B, as in the earlier Shell. The artboards and the Shell brief were updated for it. | Owner: the artboard lacked it; the original was well done. |

Givens, not asked:
- The bell and Recent are scoped to the Organization, not the person; this holds while there is one person (row 234).
- Dark theme: the frame uses the existing tokens (row 211 stays open).
- A disabled entry uses the disabled look `@helios/ui` already has for a menu item.
- Opening Titration still shows today's Home.
- Bell wording: the artboard says "2 new for you, opens Tasks", but the number is the open tasks, not what is new. The accessible name is "N to do, opens Tasks", and "Tasks" with no count (pending row 238).

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `packages/ui` | Title in the top bar, the bell, the Recent section, the split container | `.agents/skills/ui/SKILL.md`, `docs/decisions/0012-helios-ui-component-library.md`, `packages/ui/README.md`, `packages/ui/src/components/topbar/`, `packages/ui/src/components/sidebar/` |
| `apps/web` | Entries, routes, the menu, the top bar, the bell | `docs/modules/00-shell/shell-frame/brief.md`, `docs/design/modules/00-shell/brief.md`, `docs/decisions/0013-web-app-architecture.md`, `apps/web/README.md`, `apps/web/src/shell/` |
| `docs/decisions` | ADR 0013's route table and entries describe the earlier menu | `docs/decisions/0013-web-app-architecture.md` |

Artboards: `docs/design/mockups/conversation-first/project/Main.dc.html`, `Artifact-Open.dc.html`, `Tasks.dc.html`, `conversation-first.css`.

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-ui-frame-parts` | The four new parts of the frame exist in `@helios/ui` and are seen in its catalog, light and dark | 4 |
| `02-menu` | The application shows the new menu; earlier pages stay reachable by address | 3 |
| `03-top-bar-and-bell` | The top bar follows the artboard and the bell counts open tasks and opens Tasks | 2 |

For the pull request: `ROADMAP.md` gets the feature's line (commit-and-pr skill); it is stale as a whole (row 230).

## Design gaps recorded

- Row 205 amended: a way to reach Transforms and Monitoring from the menu when the data modules are adapted.
- Row 238 added: the bell's wording ("new for you" on the artboard, open tasks in the product).
- Rows 211, 212, 214, 215, 216 and 234 stay open and bound this feature.

## Open questions

None. The briefing does not end with open questions.
