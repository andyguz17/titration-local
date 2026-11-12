# Ticket 02 · Chart point keyboard and clear

Feature: `assistant-selection-ask` · Epic: `03-chart-point-selection` · Size: S · Depends on: `03-chart-point-selection/01-chart-point-registered`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/assistant-selection-ask/brief.md` (the "given" paragraph)
- `docs/design/modules/00-shell/brief.md`, point 10 (shortcuts: ⌘I everywhere)
- `AGENTS.md` (rules 1, 2, 8, 9, 10)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/src/components/chart/chart-context.tsx` and `chart-from-spec.tsx` (how a chart's selection is controlled and cleared: `defaultSelection`, `onSelectionChange`; whether the library clears on Esc already; read the stories `chart-from-spec.stories.tsx`)
- `apps/web/src/shell/shortcuts.ts` (Mod+I from ticket 01/04), `apps/web/src/pages/analyses/BlockOutputView.tsx` (ticket 03/01), `apps/web/src/stores/selection.ts`

## Requirement

One selection at a time, and the keyboard works for chart points.

- Mod+I with a `chart-point` selection in the registry does what the chart's Ask does (ticket 01/04 already triggers `askAbout` for any `current`; verify it covers this kind, and that the Shell bar still renders nothing for it).
- Esc while a chart point is selected and the Assistant composer does not have focus clears the chart's selection and the registry.
- Clicking in the page outside the chart and outside the Ask button clears the chart's selection and the registry (the library may already do this; the page must make sure the registry follows).
- Selecting text in a commentary block while a chart point is selected replaces the registry's `current` (the registry already does) and clears the chart's ring: the chart's selection is controlled from the page so that when the registry's `current` is not this chart's point, the chart shows no selection.
- Clicking a point while a text selection is active collapses the browser's text selection and the registry holds the point.

## Acceptance

1. Given W13 selected on the Document, when Control+I (Meta+I on macOS) is pressed, then the dock opens on a new Conversation with the chip "W13 · 19.9%".
2. Given W13 selected and the Assistant closed, when Escape is pressed, then the ring, the label and the Ask button are gone and the registry is `null`.
3. Given W13 selected, when text in block b8 is selected, then the chart shows no ring and the bar is under the text; the registry's `current.kind` is `text`.
4. Given a text selection with its bar, when W13 is clicked, then the bar under the text is gone, the point is ringed and the registry's `current.kind` is `chart-point`.
5. Given W13 selected, when the person clicks on the page's blank area, then the ring and Ask are gone.
6. `pnpm --filter @titration/web test` passes with tests whose titles contain `chart point keyboard` or `one selection at a time`; `check` is green.

## Constraints

- Do not change `packages/ui`.
- Esc inside the composer keeps its current meaning (closing the slash menu etc.); the new Esc handling only applies when no editable element has focus.
- No custom CSS.

## Out of scope

- Series selections, keyboard navigation between points (library concern).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
