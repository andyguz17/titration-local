# The mark of what a version added

Slug: `analysis-new-mark` · Created: 2026-12-15 · Branch: `feat/analysis-new-mark` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/analysis-new-mark`

## Request

`/analyze analysis-new-mark`: build the feature of `docs/modules/02-analysis/analysis-new-mark/brief.md`.

## Understanding

A person who opens an analysis sees what its latest version brought: a thin accent rule on the left of the part and the tag "New in version N" above it. The line under the header says how many parts carry the mark, "1 new in this version", and each click on it goes to the next one. The orb with its dots, the bar on hover with "Seen" and the button at the foot of the page are gone, in the product, on the server and in the documents. Nothing is pressed to settle the mark: it leaves when the next version is made.

## Scope

In:
- The rule and the tag on every part the latest version added or changed, in the analysis page and in every other page that uses the same frame (the playbook studio)
- The count on the line under the header of an analysis, and its click to the next marked part
- The mark and the count with the latest version open only
- Seen retired end to end: control, per-person storage, endpoint, table, contract, clients
- Board A9 redrawn, briefs and pending rows brought in line, the canvas published

Out:
- Telling a part the version added from one it changed (decision 1: both carry the same mark)
- A mark on something smaller than a block, such as a control added by a choice (pending row 330 stays open)
- A count on the version line of a playbook or a report (no board draws it)
- The bar of an earlier version (`analysis-earlier-version`), adding from a preview (`analysis-add-from-preview`)
- The orb elsewhere: Start, the loaders, "Being made", the brand mark stay as they are

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | What does a part carry that the version changed, not added? | The same rule and the same tag "New in version N"; the count counts it (option A of three drawn in a proposal canvas) | It is what the boards draw and needs nothing from the server; pending row 335 |
| 2 | Several marked parts (settled by logic) | Each its own rule and tag; "2 new in this version" | Decision 27 |
| 3 | A click after the last marked part (settled by logic) | Goes back to the first | The only reading that never leaves the control dead; closes that part of pending row 320 |
| 4 | The count as a control (settled by logic) | A text button reachable by keyboard, with the focus ring and hover of the product's links | ui skill line 43; pending row 334 |
| 5 | Order of the line (settled by logic) | As A16 draws it: the count after the sentence and its time | The board wins on layout |
| 6 | Seen (settled by logic) | Removed from every layer; no data migration | Rule 20, backend skill; everything stored is wiped on deploy |
| 7 | An earlier version open (settled by logic) | No rule, no tag, no count | Decision 27; closes pending row 262 |
| 8 | The playbook studio (settled by logic) | Same marked part (shared component), latest version only; no count on its line | One component; no board draws a count there |
| 9 | Parts smaller than a block (settled by logic) | Not marked, as today | Pending row 330 stays open |
| 10 | Board A9 (settled by logic) | Redrawn with "New in version N" and the count, published | Pending row 319 |
| 11 | Differing blocks that follow one another (settled by logic) | They are one part: one rule down all of them, one tag above the first, counted once | A16 draws the sentence and its table under one rule, with "1 new in this version" |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `packages/ui` | The marked part, the version line's count; orb mark, bar, foot button retired | `docs/modules/02-analysis/analysis-new-mark/brief.md`, `.agents/skills/ui/SKILL.md`, `packages/ui/README.md` |
| `apps/web` | The frame and its host: count, go to the next part, latest version only, Seen wiring removed | `apps/web/README.md`, `apps/web/src/artifact-frame/` |
| `services/titration` | Seen use case, endpoint, table, DTO field, OpenAPI | `.agents/skills/backend/SKILL.md`, `services/titration/README.md` |
| `services/mcp` | Client regenerated from the contract | `services/mcp/README.md` |
| `docs/` | Board A9, briefs, pending rows, artifacts registry | `.agents/skills/refine-canvas/SKILL.md`, `.agents/skills/mockup-artboards/SKILL.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-mark-and-count` | The rule, the tag and the count that goes to each marked part, on the latest version only; no orb, dots, bar or foot button | 3 |
| `02-seen-leaves-the-server` | Nothing on the server keeps or answers Seen | 1 |
| `03-boards-and-docs` | A9, the briefs and the pending rows say what the product does; canvas published | 1 |

## Design gaps recorded

Rows 334 (states of the count as a control, open) and 335 (the mark on a changed part, decided) in `docs/design/05-pending.md`, commit `4d4b1b1f` on `feat/analysis-new-mark`. The proposal canvas "Analysis · proposal 2026-12-15 · the mark on a changed part" (slug `8147dd4a-7e22-479f-8bef-850d1f02f5d0`, sources in `proposal/`) is deleted by the orchestrator once epic 03 is committed.

## Open questions

None. The briefing does not end with open questions.
