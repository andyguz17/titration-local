# Ticket 01 · Decision log rows in the Shell and Analysis briefs

Feature: `frame-scroll` · Epic: `01-decision-log` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 3, 4, 9, 10, 13, 16)
- `.agents/skills/design-brief/SKILL.md`, the Decision log row format (date, version label, what was decided and why)
- `docs/design/modules/00-shell/brief.md`: point 4 (the dock) and the Decision log (last row `2026-11-03 | v15`)
- `docs/design/modules/02-analysis/brief.md`: points 4 and 5 (block list data line, outputs), Patterns, and the Decision log (last row `2026-11-03 | v4`)
- `.claude/workflow/features/frame-scroll/brief.md` (the decisions, table "Decisions from the briefing")

## Requirement

Record the briefing's decisions in the two briefs, in place, English, so the Decision logs state them before the code exists.

Shell brief:

1. A new last row of the Decision log: `| 2026-11-05 | v16 | **The frame owns the scroll** (`frame-scroll` briefing, decided with Andy in text; nothing changes look, so no canvas; #114, #37): …`. The row states, in one paragraph: the topbar and the notice bar never scroll; a plain page scrolls as a whole below them; a list-and-detail page keeps its page head, the list scrolls on its own, the detail keeps its header at the top and previous/next at the foot while the rest scrolls; table column headers stick to the top of their scroll area; the Assistant dock keeps its own scroll and scrolling it never moves the page. Then, in the same row under a second bold lead **The Conversation follows the newest text**: while the person is at the bottom the Conversation follows the text as it streams; scrolling up pauses the follow; returning to the bottom resumes it; sending a message always goes to the end; no new control (a "Go to the end" button was declined as undrawn).
2. In point 4 (the dock), one added sentence in the walkthrough voice saying the dock scrolls on its own and follows the newest text unless the person has scrolled up.

Analysis brief:

3. A new last row of the Decision log: `| 2026-11-05 | v5 | **Fixed head in every view, virtualized tables** (`frame-scroll` briefing, decided with Andy in text; nothing changes look; #114, #105): …`. The row states: inside an analysis the head, the views line and the parameters stay in Editor, Document, Runs and History; in the Editor the block head, its code when shown and its failure notice stay, only the output scrolls, the data line stays visible under it and previous/next stays at the foot; result tables (Editor, Document, Runs detail, view sample rows) draw only the rows in view and every row is reachable by scrolling, so the data line reads `3,917 rows` with no cap shown ("showing the first N" remains only for a compute table the service truncated); the stored cap of 100,000 rows (`AnalysisRuns__MaxOutputRows`, service README) stays the only limit; serving rows in windows is tracked in #116.
4. One added sentence where the brief describes a block's output (point 5 or Patterns) saying the output scrolls under the block head and a long table draws only the rows in view.

## Acceptance

1. Given the Shell brief, when its Decision log is read, then its last row is dated `2026-11-05`, labelled `v16`, contains the bold leads **The frame owns the scroll** and **The Conversation follows the newest text**, and mentions `#114`, `#37` and `frame-scroll`.
2. Given the Analysis brief, when its Decision log is read, then its last row is dated `2026-11-05`, labelled `v5`, contains the bold lead **Fixed head in every view, virtualized tables**, and mentions `#114`, `#105`, `#116`, `100,000` and `frame-scroll`.
3. Given the two briefs, when the sentences about the dock (Shell point 4) and the block output (Analysis) are read, then each has exactly one new sentence that says, respectively, that the dock scrolls on its own and follows the newest text unless the person scrolled up, and that the output scrolls under the block head and a long table draws only the rows in view.
4. Given the worktree, when `git status --short` is read after the edits, then only the two briefs are modified: no change to `docs/design/05-pending.md`, `docs/design/03-artifacts.md` or `docs/design/mockups/`.

## Constraints

- English, sentence case, vocabulary of AGENTS.md rule 9: *Assistant*, *Conversation*, never "chat"; *dock*; *block*; *output*; *data line*.
- Rows follow the existing table columns of each Decision log exactly (three columns: date, version, text). No new sections, no restructuring, no rewriting of earlier rows.
- The version label continues each table's own sequence (Shell: v15 → v16; Analysis: v4 → v5). `docs/design/03-artifacts.md` keeps the canvas versions it has: no artboard changed.
- Keep each added sentence short and in the walkthrough voice of the brief.

## Out of scope

- Any change to `docs/design/05-pending.md`, `03-artifacts.md`, the mockups or the canvases.
- The README dated lines of `apps/web` and `packages/ui`: the code tickets add them.
- Any code.

## Definition of done

- The four acceptance statements hold.
- `git diff --stat` in the worktree lists only the two briefs.
- Nothing committed; the report lists the files touched.
