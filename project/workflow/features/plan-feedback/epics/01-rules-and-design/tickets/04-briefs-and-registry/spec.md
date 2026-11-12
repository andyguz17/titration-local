# Ticket 04 · Briefs and registry

Feature: `plan-feedback` · Epic: `01-rules-and-design` · Size: S · Depends on: `01-rules-and-design/02-analysis-canvas-v25`, `01-rules-and-design/03-shell-canvas-v15`

Done by the analyst in the planning session.

## Read first

- `.agents/skills/design-brief/SKILL.md`
- `docs/design/modules/02-analysis/brief.md` (Design line, walkthrough point 9, Artboards A4 and A13, States "Empty draft", Decision log)
- `docs/design/modules/00-shell/brief.md` (Design line, Artboards S4f–S4k, States Loading, Decision log)
- `docs/design/03-artifacts.md` (Shell and Analysis rows), `docs/design/05-pending.md` (rows 115, 123, 124 and the dated notes after the table)

## Requirement

The repo records the decision of 2026-11-03 in the one place for each fact.

- Analysis brief: Design line says version 25, 28 artboards; walkthrough point 9 describes the Plan in progress as decided (one card, spinner on the step, trace line under the card, question with no spinner, Stop in the composer, "Stopped after step N of M" with Continue); A4 and A13 rows updated and A25–A28 added; States "Empty draft" updated; Decision log row 2026-11-03 v4 listing the decisions and pointing to this feature.
- Shell brief: Design line says version 15; S4l `Assistant-Trace` row; States Loading describes the trace line and its finished labels ("Thought for N s", "Worked for N · k steps"); Decision log row 2026-11-03 v15.
- `03-artifacts.md`: Shell row "Published v15 (2026-11-03: …what changed…)", Analysis row "Published v25 (2026-11-03: …what changed…)"; a dated line under the table naming the proposal canvas as explored and deleted.
- `05-pending.md`: rows 115, 123 and 124 read "done 2026-11-03, `plan-feedback` (Analysis v25 / Shell v15)"; a dated note after the table.

## Acceptance

1. Given the four documents, then every version number agrees: brief Design lines, `03-artifacts.md` rows and the canvases' titles.
2. Given rows 115, 123 and 124, then each reads `done 2026-11-03`.
3. Given the Analysis brief, then "chat", "Pause" and "Edit plan" no longer describe the Plan (A4, A13, point 9).

## Constraints

- One fact in one place (rule 3): the decision text lives in the Decision log rows; `03-artifacts.md` says what changed in the canvas; pending rows only point.
- English; dates as 2026-11-03.

## Out of scope

- `docs/modules/02-analysis/analysis-plans/brief.md`: a built feature brief; its States table is history.

## Definition of done

- Committed on `feat/plan-feedback` as `docs(design): record the Plan card and trace line decisions of 2026-11-03`.
