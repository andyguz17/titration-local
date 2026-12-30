# A saved analysis says where it started and names itself

Slug: `saved-analysis-origin-and-name` · Created: 2026-12-15 · Branch: `feat/saved-analysis-origin-and-name` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/saved-analysis-origin-and-name`

## Request

`/analyze sabes analysis and origin name`: the feature `saved-analysis-origin-and-name`, whose brief is `docs/modules/02-analysis/saved-analysis-origin-and-name/brief.md`.

## Understanding

Today an analysis keeps for ever the title it was made with, so two people who start from the same playbook end with two analyses of the same name, and the header does not say which version of the playbook it started from. After this, the Assistant names the analysis by what it is on its latest version, no two saved analyses of one playbook share a name, a person renames it by a double click on its name, and the header of a saved analysis says the playbook and version it started from and whether it was changed. The playbook is never touched by any of it.

## Scope

In:
- The subtitle of a saved analysis: "saved in the Library", "started from the playbook <name> <version>", ", changed here" when it has more than its first version; the playbook's name is a link
- The Assistant gives and updates the name on every version, draft included, until a person renames it
- A name a saved sibling has (same playbook, same Organization) is refused: when naming, when making the analysis and when saving
- Rename by a double click on the name in the header, on a draft and on a saved analysis
- The current name wherever the analysis is named: header, Library, the Conversation's row, a report's line
- The boards of the states no artboard draws, and A5 with today's wording

Out:
- Renaming from a row of the Library (pending row 334; `library-analyses-by-playbook` redraws the table)
- What the header says when the playbook was removed or updated, and a link to that one playbook (pending row 335; `playbook-update`)
- Unique names among analyses with no playbook (pending row 336)
- Start, the Library grouped by playbook, opening a saved analysis: `start-saved-per-question`, `library-analyses-by-playbook`, `assistant-opens-saved`
- The note of a row in the Library and the subtitle of a report: they keep today's words
- Any conversion of stored analyses: everything stored is wiped on deploy

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | When does an analysis get its own name? | The Assistant names it as it works: on every version it gives the name that fits that version, draft included. Save to Library never changes the name | Owner, 2026-12-15. The Save button stays instant and needs no model |
| 2 | Where does a person rename? | A double click on the name in the header; Enter keeps it, Escape leaves it. Not from the Library | Owner, 2026-12-15. The pattern of the Conversations list |
| 3 | After a person renames | The Assistant no longer changes that name | Settled by logic: the rule of playbooks and of Conversations (ADR 0033) |
| 4 | Who are siblings | Analyses saved in the Library, in the Organization, whose origin is the same playbook (by its stored name). Names are compared trimmed and without regard to case | Settled by logic: the brief's rule; the origin holds the name and version only |
| 5 | A draft whose name a sibling took meanwhile | Save to Library does not save; the person is told "Another analysis from this playbook already has this name. Rename this one, then save it." | Settled by logic: the rule is kept outside the Assistant |
| 6 | Saved exactly as the playbook gave it | The subtitle ends at the version, without ", changed here" (the analysis is on its first version) | Settled by logic |
| 7 | Saved, no playbook | "Analysis · saved in the Library · made by the Assistant, no playbook"; no rule of unique names | Settled by logic; pending row 336 |
| 8 | The link on the playbook's name | The Playbooks page, as the report's subtitle does today; same text when the playbook was removed or updated | Settled by logic; pending row 335 |
| 9 | A draft | Its subtitle keeps today's words; its name is a link to Playbooks as A2 and A20 draw; it can be renamed too, or decision 5 would leave no way out | Settled by logic |
| 10 | The same name everywhere | Header, Library, the Conversation's row and a report's line show the current name; the top bar is the Conversation's name and is untouched | Settled by logic: the brief's acceptance |
| 11 | A name taken, when renaming | The name is not kept, the box stays open and a line under it reads "Another analysis from this playbook already has that name." | Settled by logic; drawn in epic 01 |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/design/mockups/conversation-first` | Boards of the undrawn states, A5's wording | `.agents/skills/refine-canvas/SKILL.md`, `.agents/skills/mockup-artboards/SKILL.md`, `docs/design/modules/02-analysis/brief.md` |
| `services/titration` | Name an analysis, who named it, the sibling rule | `.agents/skills/backend/SKILL.md`, `docs/decisions/0038-playbooks-as-files-in-titration.md` point 9, `docs/decisions/0043-a-report-belongs-to-one-analysis-and-saved-work-comes-first.md` point 5 |
| `services/mcp`, `services/assistant` | The Assistant's tool to name, its skill, the Conversation's row | `.agents/skills/backend/SKILL.md`, `services/assistant/.agent/skills/product/analysis-page/SKILL.md` |
| `apps/web`, `packages/ui` | Subtitle, the name edited in place, the lines of a name taken | `.agents/skills/ui/SKILL.md`, `docs/design/modules/00-shell/brief.md` (rename in place) |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-rename-boards` | The states no artboard draws are on the boards and in the briefs | 1 |
| `02-origin-in-header` | The header of a saved analysis says where it started | 2 |
| `03-self-naming` | The Assistant names the analysis; siblings never share a name | 4 |
| `04-rename-by-hand` | A person renames by a double click on the name | 2 |

## Design gaps recorded

Rows 334, 335 and 336 of `docs/design/05-pending.md` (commit `17f9efda` on `feat/saved-analysis-origin-and-name`). Owed in `/execute`: publish the new boards to the design canvas once ticket `01-rename-boards/01-draw-rename-states` is in.

## Notes for the orchestrator

- The model-free validations publish a playbook of their own with a preamble adapted from `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/epics/05-playbook-versions/tickets/01-versions-stored/validation.md`; a step gone stale against the routes is fixed in the validator's prompt.
- Validations of `03-self-naming/03-assistant-names` and `03-self-naming/04-current-name-everywhere` use the live Assistant: probe the key with one real turn first.

## Open questions

None. The briefing does not end with open questions.
