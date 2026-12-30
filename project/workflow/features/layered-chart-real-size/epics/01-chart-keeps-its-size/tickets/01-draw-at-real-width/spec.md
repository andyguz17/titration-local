# Ticket 01 · Draw the layered chart at its real width

Feature: `layered-chart-real-size` · Epic: `01-chart-keeps-its-size` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 4, 9, 11, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/13-study/brief.md`, screen ST2 and the Decision log
- `packages/ui/src/components/layered-chart/` (component, stories, test)
- `packages/ui/src/components/chart/stacked-bar-chart.tsx`: `useMeasuredWidth`, the pattern to reuse
- `apps/web/src/pages/study/StudyConversationContext.tsx`: the only app use

## Requirement

The layered chart fills the width of its container and is always 290 px high. One unit of the drawing is one pixel of the screen, so text, strokes and points show at the size they are written at. When the container changes width the chart follows, wider or narrower.

**Labels.** No label overlaps another and none leaves the chart:

- The label of a marked point stands on the left of its point, as today. When it does not fit there it goes to the right; when it fits on neither side it is not written.
- A band label ("Question 1") that does not fit between its start and the start of the next band, or the end of the chart, is not written.
- When two labels would still overlap, the one that stays is, in this order: the label of the marked point, the last note ("at the end"), the first note ("at the start"), the band label.
- A label that is not written is left out whole: never cut, never with an ellipsis, never smaller. The marks, points and layers are always drawn.

**Points.** The area that picks a point stays centred on its point where there is room and never leaves the chart. The picked line and its total stand on the picked point at any width. Today both are placed at the middle of the click area, so an area cut short at the edge of the chart must not take them with it.

**First paint.** The chart does not show at one width and then jump to another.

**Without a measure** (tests, no `ResizeObserver`): the chart is drawn at 720 px, so existing tests keep passing unchanged.

## Acceptance

1. In containers of 320, 720 and 1450 px the chart is as wide as its container and 290 px high, and the scale of the drawing is 1.
2. Text shows at 11 or 12 px in all three.
3. No two labels overlap and no label leaves the chart in any story.
4. A mark near the start of a wide enough chart has its label on the right of its point.
5. With two points, both click areas are inside the chart and both points can be picked.
6. The picked line stands on the picked point (1 px tolerance) at every width.
7. Resizing the container up and down resizes the chart both ways.

## Stories

Keep `Context` and `CacheLostPicked` as they are, at most 720 px wide. Add these to `Charts/LayeredChart`, with exactly these export names (the validation opens them by id):

| Export | Container | Data |
|---|---|---|
| `Wide` | fixed 1450 px | as `Context` |
| `Narrow` | fixed 320 px | as `Context` |
| `TwoPoints` | fixed 1450 px | the first two points, one band "Question 1", no mark, notes that agree with the two totals |
| `MarkNearTheStart` | fixed 720 px | as `Context`, with the same mark label on the second point |

The new containers replace the 720 px limit of the shared decorator, not sit inside it. Tag as `inferred` what the board does not draw (`packages/ui/README.md`).

## Constraints

- Share `useMeasuredWidth` instead of writing a second copy; `StackedBarChart` must behave as before. State its callers in the report (rule 2).
- Keep the labels as SVG text in their current order: the existing test reads them.
- Tokens only, no hex. No new dependency. No visible change at 720 px, except where two labels overlapped.
- The motion of the layers, the reduced-motion behaviour, the keyboard and the names of the buttons stay as they are; a resize does not replay the motion.
- The header comment of the component says the drawing scales with its container: correct it (rule 13).
- Add one row to the Decision log of `docs/design/modules/13-study/brief.md`: 2026-12-22, issue #772, the chart keeps its height and text size at any width; the narrow window is pending row 374.

## Out of scope

- `ColumnSpark`, `Sparkline` and any other drawing that stretches.
- The page layout, the board and its generator.
- Thinning points, new props, or changes to what the chart shows.
- Tests of sizes, colours or classes (rule 20): the stories are the check.

## Definition of done

- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @helios/ui build` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
