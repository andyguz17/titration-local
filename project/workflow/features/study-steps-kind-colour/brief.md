# The rows of Steps in Study carry the colour of their kind of step

Slug: `study-steps-kind-colour` · Created: 2026-12-22 · Branch: `fix/study-steps-kind-colour` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/study-steps-kind-colour`

## Request

GitHub issue #773, "Study: the rows of Steps have no colour for the kind of step, as the board draws them". Each row gets a 10 px square between the number and the name, in the colour its bar has in the lanes and in their legend. A failed step reads in the danger colour, and the picked row is drawn as the board draws it.

## Understanding

On the page of one question in Study, the person sees bars over time and, under them, the list of the same steps. Today the list is plain text, so a row cannot be tied to its bar. After this, each row carries a small square in the colour of its bar, a failed step stands out, and the picked row is tinted with its name in bold.

## Scope

In:
- The square of each row, a failed step included
- The word "failed" in the danger colour, semibold
- The picked row: tinted ground, bold name
- The other measures of the same row that differ from the board: height, number, time and mono name sizes, long names cut with an ellipsis, the pointed row
- One source for the colour of a step, shared by the list, the lanes and the legend

Out:
- The look of the lanes, their legend and the detail of the picked step (the issue excludes them)
- Any change to the contract of `packages/ui` charts

## Decisions from the briefing

No question was needed; the person agreed to this list and to the structure on 2026-12-22.

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Which colour does a failed step's square take? | The one of "A step that failed" (`chart-5`), whatever its kind | Its bar and the legend already do so |
| 2 | Is the word "failed" the same colour as the square? | No: the word is the danger colour, semibold | The board draws both |
| 3 | Grey or tinted ground for the picked row? | The board's tint of the first series colour | Boards win over the library's general grey rule; the pull request states the exception |
| 4 | Are the row differences the issue does not list included? | Yes | Same rows, same board |
| 5 | New tests for the colours? | None | AGENTS.md rule 20 and the ui skill: looks are not tested |
| 6 | Branch name? | `fix/`, not `feat/` | AGENTS.md rule 19 for a bug |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `apps/web/src/pages/study` | The rows and the map from a kind to its colour | `docs/design/mockups/conversation-first/gen/study.css`, `docs/design/modules/13-study/brief.md`, `.agents/skills/ui/SKILL.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-steps-rows-as-drawn` | The rows of Steps read as the board draws them | 1 |

## Design gaps recorded

None. `ROADMAP.md` does not change either: this is a bug, not a roadmap feature. The pull request carries `Closes #773`.

## Open questions

None.
