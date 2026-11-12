# Ticket 01 · Chart point registered

Feature: `assistant-selection-ask` · Epic: `03-chart-point-selection` · Size: M · Depends on: `01-selection-bar/04-selection-bar-and-shortcut`, `02-selection-context-and-starters/03-selection-starters-in-conversation`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/assistant-selection-ask/brief.md` (decisions 1, 6)
- `docs/design/modules/00-shell/brief.md`, point 7 (chart point starters)
- `docs/design/mockups/shell/Select-Chart.dc.html`: the point W13 ringed with the label "19.9%", the Ask bar near it, the chip "W13 · 19.9%"
- `docs/design/modules/02-analysis/brief.md`, "Selection per block type" (a chart point or series)
- `AGENTS.md` (rules 1, 2, 8, 9, 10, 12)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/src/components/chart/chart-from-spec.tsx` (`defaultSelection`, `onSelectionChange`, `onAsk`, `askAllowed` from `interaction.actions`), `chart-context.tsx` (`ChartSelection`, `onAsk`, `askLabel`, `askShortcut`), `chart-plot.tsx` (how the chart renders `SelectionAsk` at the point and names the point), `chart-spec.ts` (`interaction`), the stories `chart-from-spec.stories.tsx` and `bar-chart.stories.tsx`
- `apps/web/src/pages/analyses/BlockOutputView.tsx` (`ChartFromSpec spec data`), `apps/web/src/pages/analyses/blocks.ts`
- `apps/web/src/stores/selection.ts`, `apps/web/src/stores/assistant.ts` (`askAbout`)
- `services/titration/Titration.Infrastructure/Database/Migrations/005_northgate_sample.sql`, the output `tests-pending-at-discharge-b6-o1` (spec with `interaction.select: "point"`, no `actions`)

## Requirement

Chart outputs of an analysis take part in the selection. In `BlockOutputView` (used by the Document and the Editor's block detail), every chart output whose spec has `interaction.select` set is rendered with the Ask action enabled when the Assistant is enabled: the page passes the spec with `interaction.actions` containing `"ask"` (adding it when the spec does not list it; a spec with `select` unset or `"none"` is left alone), `askLabel` "Ask", `askShortcut` from `modKey`, and:

- `onSelectionChange(selection)`: when `selection` is a point, the page writes to the registry a selection of kind `chart-point` with `id` the block id, `label` the point's name as the chart names it (`"W13 · 19.9%"`), `excerpt` `"<block title> · <point name>"` (`"Weekly pending rate · W13 · 19.9%"`), and `anchor` the bounding rectangle of the selected point's element; when `selection` is `null` the registry is cleared if its current selection is this chart's. A series selection is not registered in this feature (the registry is cleared).
- `onAsk(selection)`: the same as the Shell bar's Ask: `askAbout(currentPage, current)` and clear the registry.
- The kind `chart-point` is registered once by the Analysis pages: `registerKind("chart-point", { comment: false, assign: false })`.
- The Shell bar of ticket 01/04 must not render a second Ask for a chart point: while `current.kind` is `chart-point` the Shell bar renders nothing, because the chart draws its own `SelectionAsk` at the point (SelectionAsk README: never a second selection menu). The registry still holds the selection so ⌘I works (ticket 02).
- The ring, the value label and the Ask button come from the library; the app adds no CSS.

The Conversation opened reads the chip "On [W13 · 19.9% ×]", tab "W13 · 19.9%", empty state "Ask about this point", "Answers stay here.", and the four chart point starters (epic 02); turns carry `context.selection` with kind `chart-point`.

## Acceptance

1. Given the Document of `tests-pending-at-discharge` with the Assistant enabled, when the point W13 of "Weekly pending rate" is clicked, then the point is ringed with the label "19.9%", a button "Ask" is shown next to it, and the registry's `current` is `{ kind: "chart-point", id: "tests-pending-at-discharge-b6", label: "W13 · 19.9%", excerpt: "Weekly pending rate · W13 · 19.9%", anchor }`.
2. Given W13 selected, when "Ask" is clicked, then the dock opens on a new Conversation with tab "W13 · 19.9%", chip "W13 · 19.9%" with a remove button, title "Ask about this point", "Answers stay here." and the starters "Explain this point", "Rows behind it", "Why it changed", "Annotate".
3. Given that Conversation, when a starter is clicked, then the turn's `context.selection` is `{kind: "chart-point", id: "tests-pending-at-discharge-b6", label: "W13 · 19.9%", excerpt: "Weekly pending rate · W13 · 19.9%"}`.
4. Given the Assistant disabled, when W13 is clicked, then no "Ask" button appears (the chart may still ring the point) and nothing is registered.
5. Given the Editor with block "Weekly pending rate" in the detail, then 1 and 2 hold there too.
6. Exactly one "Ask" button is in the page while a chart point is selected.
7. `pnpm --filter @titration/web test` passes with tests whose titles contain `chart point`; `check` is green; the ui skill checks pass.

## Constraints

- Do not change `packages/ui`; if the library lacks something needed, stop and report it (the orchestrator decides), do not restyle in the app.
- Orchestrator decision (2026-10-26, attempt 2): `ChartFromSpec` lacks `askLabel` and `askShortcut`. Add the two optional props to `ChartFromSpec` as pure pass-through to `ChartContainer` (the context already carries them), with one unit test and nothing else in `packages/ui` (no restyling, no story change). The app then passes `askLabel` "Ask" and `askShortcut` from `modKey`, so Windows and Linux show Ctrl+I as the brief requires. The chip label stays the chart's own point name (previous line); do not build "W13 · 19.9%" in the app.
- The spec passed to the chart is a copy with `actions` added; the stored output is never modified.
- Vocabulary: "Ask", "Assistant", "Conversation".
- Orchestrator decision (2026-10-26, attempt 3): the library's point name ("W13, Pending rate 19.9%") is an accessibility name and stays unchanged in `packages/ui`. The chip `label` is built by the app as `<x value> · <formatted y value>` ("W13 · 19.9%") from the selected point's data in the `ChartSelection` object and the spec's value format, never by parsing an aria-label. This is the label the brief, the Select-Chart artboard and the validation require; the earlier "chart's own point name" line in this spec was wrong and is withdrawn.
- Never log the label or the excerpt.

## Out of scope

- Keyboard, Esc and click-away behaviour (ticket 02). Series selections. Bar charts' day selection beyond what the library already does (they register the same way if `onSelectionChange` reports a point; no special work).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
