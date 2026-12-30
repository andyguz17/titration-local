# The chart of how the context grew keeps its size at any width

Slug: `layered-chart-real-size` · Created: 2026-12-22 · Branch: `fix/layered-chart-real-size` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/layered-chart-real-size`

Issue: resolves #772 (https://github.com/HeliosSoftware/titration/issues/772)

## Request

"772 gh issue": the chart "How the context grew" on the page of one Conversation in Study is a fixed 720 x 290 drawing stretched to the width of its column. On a wide window its text shows at about twice its size, its lines and points get heavier, and its height pushes the picked moment below the fold. Expected: the chart fills its width, its text stays at 11 to 12 px, strokes and points keep their weight, and the height is fixed or bounded.

## Understanding

A person who opens a Conversation in Study sees the same chart at any window width: same letters, same lines, same height. A wider window only spreads the points further apart. In a narrow window the text stays readable, and a label with no room is left out instead of written over another.

## Scope

In:
- The layered chart is drawn at the real width of its container, 290 px high.
- Labels never overlap each other or leave the chart.
- The areas a person clicks to pick a point stay inside the chart.
- Stories that show it wide, narrow, with two points and with a mark near the start.

Out:
- What the chart shows, its colours, its motion and how a point is picked: the issue leaves them as they are.
- The small columns of the Conversations table: the issue names them as the same component, but they are `ColumnSpark`, which has no text and a fixed height.
- The two-column layout of the page and any phone layout: not part of the issue.
- Thinning the points of a very long Conversation: not part of the issue.

## Decisions from the briefing

Approved by the person on 2026-12-22 as one plan.

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | How high is the chart? | Always 290 px | The height the board draws; at the board's width it shows at about 278 px |
| 2 | What size are text and strokes? | The drawn ones at any width: text 11 and 12 px, strokes and points as drawn | The board, and the rest of the page |
| 3 | What happens to labels in a narrow window? | One that does not fit is not written; the label of the marked point goes to the other side of its point first | Real size makes them collide where shrinking hid it; not drawn, pending row 374 |
| 4 | How far do the click areas of the points reach? | Never outside the chart | With few points the outer ones cover the column on the left, and real size would make it slightly worse |
| 5 | How is it checked without real Conversations? | Stories at several widths | Study has no seeded data |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `packages/ui/src/components/layered-chart/` | The component, its stories and its test | `.agents/skills/ui/SKILL.md`, `packages/ui/src/components/chart/stacked-bar-chart.tsx` (existing measured-width pattern) |
| `docs/design/modules/13-study/brief.md` | Decision log row | `AGENTS.md` rule 4 |

Only app use, expected to need no edit: `apps/web/src/pages/study/StudyConversationContext.tsx`.

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-chart-keeps-its-size` | The chart keeps its text, strokes and height at any width | 1 |

## Design gaps recorded

Row 374 of `docs/design/05-pending.md`: the narrow window is not drawn. Rows 372 and 373 are taken by the open pull request #765.

## Open questions

None. The briefing does not end with open questions.
