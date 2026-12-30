# Ticket 02 · Design documents: product map, briefs, ADR and pending rows

Feature: `library-split-and-assistant-focus` · Epic: `01-design` · Size: M · Depends on: `01-design/01-boards`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/library-split-and-assistant-focus/brief.md`
- `.agents/skills/design-brief/SKILL.md`
- `AGENTS.md` rules 3, 4
- `docs/design/00-product-map.md` (l.25, 29, 58, 66, 79)
- `docs/decisions/0013-web-app-architecture.md` (l.31, menu amendment)
- `docs/design/modules/00-shell/brief.md` (menu S17, S8–S17 table, S15 Conversations-Later)
- `docs/design/modules/11-library/brief.md`
- `docs/design/modules/01-conversation/brief.md` (composer)
- `docs/design/modules/02-analysis/brief.md`, `03-report/brief.md`, `12-playbooks/brief.md`
- `docs/design/05-pending.md` rows 117, 213, 214, 236, 245, 263, 284–287, 294, 334, 336, 346–348, 354, 357, 369
- `docs/design/03-artifacts.md` (row of Titration · conversation first)
- `docs/modules/**/brief.md` that say "Save to Library" (list them with grep)

## Requirement

Bring the design documents in line with the boards of 01-boards, editing in place (rule 4):

- Product map: saved work lives on the Analyses and Reports pages; vocabulary "Save" replaces "Save to Library"; module 11 renamed "Analyses and Reports" (folder name unchanged); analysis vs report stays two kinds, with a line pointing to #563.
- ADR 0013: a dated amendment line with the new menu (New conversation, Search, Playbooks, Reports, Analyses, Tasks; foot Data, Admin).
- Shell brief: menu S17 and the Conversations S15 row with What it saved enabled; Library brief: rewritten as the Analyses page and the Reports page (boards table with the new names, states, the reports of one analysis, Made from the analysis), with a Decision log row of 2026-12-21 listing decisions 1, 3 and settled 3–7; Conversation brief: the context bubble (decisions 4, 5, settled 12) and the scrolling rules (decision 2, settled 9, 10, 11) with Decision log rows; Analysis, Report and Playbooks briefs: "Save", "See it in Analyses", where an item opens.
- `05-pending.md`: row 117 closed (the bubble reads "On <name>", no segment), row 245 closed, and every other row naming the Library or "Save to Library" updated to the new words or closed when it no longer applies, each with "2026-12-21, `library-split-and-assistant-focus`".
- `03-artifacts.md`: the next version of Titration · conversation first with a dated line of what changed (menu, Analyses and Reports boards, bubble), status "published 2026-12-21".
- `docs/modules/**/brief.md`: "Save to Library" and Library wording replaced where they describe current behaviour.

## Acceptance

1. `grep -rn 'Library' docs/design/00-product-map.md docs/design/modules/00-shell/brief.md docs/design/modules/01-conversation/brief.md` returns only lines of dated Decision log history.
2. Pending rows 117 and 245 are closed with the feature slug and date.
3. ADR 0013 carries the amendment with the new menu order.
4. The Library brief's boards table lists exactly the Analyses-* and Reports-* boards that exist in `project/`.

## Constraints

- English. Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Organization; never chat, mapping, import, sync. The word Library never appears in what a person or the Assistant reads.
- Historical Decision log rows keep their words; only current descriptions change.
- No new document; no versioned copies (rule 4).
- Work in `/home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus` on `feat/library-split-and-assistant-focus`. Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Boards (01-boards).
- `ROADMAP.md` (issue-driven change, not a roadmap feature).

## Definition of done

- The greps of the acceptance hold.
- Nothing committed; the report lists the files touched.
