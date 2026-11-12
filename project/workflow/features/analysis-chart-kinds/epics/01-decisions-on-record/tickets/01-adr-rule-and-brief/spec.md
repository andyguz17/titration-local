# Ticket 01 · ADR, rule 10 and the Analysis brief

Feature: `analysis-chart-kinds` · Epic: `01-decisions-on-record` · Size: S · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-chart-kinds/brief.md` (sections "Decisions from the briefing" and "Chart catalog"; it is the contract of this feature)
- `AGENTS.md` (rules 3, 4, 9, 10, 13, 16, 19)
- `.agents/skills/design-brief/SKILL.md`
- `docs/decisions/0012-helios-ui-component-library.md` and one recent ADR for the format (`docs/decisions/0029-analysis-blocks-as-limited-processes.md`)
- `docs/design/modules/02-analysis/brief.md` (Walkthrough points 4–5, line "a chart spec = a chart", Decision log)
- `docs/design/01-design-system.md` §7 (l.96–111) and l.39
- `docs/design/05-pending.md` rows 18, 158, 181, 182
- `ROADMAP.md` (the line that links #97, sections Now and Next, "Last updated", "How this file stays true")

## Requirement

Record the decisions of the briefing in the repository's documents, each fact in its one place:

1. `docs/decisions/0030-echarts-behind-a-chart-adapter.md`: decisions 1, 2, 3, 5, 6, 10 and 11 of the feature brief, with the alternatives rejected (own SVG per kind, raw ECharts options, a custom escape kind, Recharts). It says it amends ADR 0012 for charts; ADR 0012 gets a one-line pointer to 0030.
2. `AGENTS.md` rule 10: append one sentence: "Chart kinds are the exception: the chart library draws them with the app's theme, so a new kind needs an entry in the chart catalog and a story in the `Charts/Catalog` gallery of `packages/ui`, not an artboard."
3. `docs/design/modules/02-analysis/brief.md`: a Decision log row dated 2026-11-10 (next brief version) saying that charts are drawn by the chart library with Titration's theme from a catalog of kinds, that the gallery is the visual reference, that a chart only draws and an earlier block prepares its table, and that the 1 CSS px per unit decision of v7 no longer applies; Walkthrough point 5 edited in place to match. The library's name is not written in the brief (the brief hides format names from users); it lives in the ADR.
4. `docs/design/01-design-system.md` §7: distributions may be drawn as histogram or box plot; the list of chart kinds points to the catalog; no pie, no 3D, no gradients, no dual axes and the six series tokens stay.
5. `docs/design/05-pending.md`: rows 18 and 158 set to `done 2026-11-10` with where they landed (ADR 0030, Analysis brief version); a dated note line at the end in the file's format.
6. `ROADMAP.md`: the #97 line moves from Next to Now; "Last updated" follows the file's own rule.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the worktree, when `docs/decisions/` is listed, then `0030-echarts-behind-a-chart-adapter.md` exists, names ADR 0012 and contains the word "adapter"; `0012-helios-ui-component-library.md` names 0030.
2. Given `AGENTS.md`, when rule 10 is read, then it contains the sentence about chart kinds with the words "catalog" and "gallery".
3. Given the Analysis brief, when its Decision log is read, then a row dated 2026-11-10 mentions the catalog and the gallery, and the brief does not contain the word "ECharts".
4. Given `docs/design/05-pending.md`, then rows 18 and 158 have a status starting with `done 2026-11-10`.
5. Given `ROADMAP.md`, then the line linking issue 97 is under the Now heading and not under Next.
6. Given `docs/design/01-design-system.md`, then §7 names histogram and box plot.

## Constraints

- English, product vocabulary (AGENTS.md rule 9). Edit documents in place (rule 4); no new document besides the ADR.
- The ADR follows the format of the existing ADRs.
- Do not touch any other rule of AGENTS.md.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any code, schema or skill file.
- Mockups or canvases: no artboard changes in this feature.
- `docs/reference/08-the-analysis-unit-of-work.md`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- No workspace check applies (documents only); `git diff --stat` touches only `docs/`, `AGENTS.md` and `ROADMAP.md` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
