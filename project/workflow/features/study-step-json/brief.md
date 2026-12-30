# What a step sent and got back reads as formatted code in Study

Slug: `study-step-json` · Created: 2026-12-22 · Branch: `feat/study-step-json` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/study-step-json`

## Request

GitHub issue #775, "Study: what a step sent and got back shows JSON as plain text, with no colours". In the briefing the person widened it: the content comes well formatted ("Prettier like"), with syntax highlighting, "basically the power of a code editor, but read-only", and well polished. It is visual only: nothing changes underneath.

## Understanding

In Study a person opens a question, picks a step and reads what the Assistant sent to a tool and what came back. Today that is one grey block. After this, JSON is indented, coloured and can be folded and copied, in the product's code editor, read-only. An answer in words or an error message still reads as text.

## Scope

In:
- JSON in both boxes: indented, coloured, numbered, foldable, copyable, long lines wrapped
- JSON that arrives squashed inside the technical wrapper of a tool result is opened and shown as the data it is
- Text that is not JSON stays text, in the same frame, with Copy

Out:
- Any change to what is sent, recorded, exported or answered by a service
- SQL, Python or page code inside a JSON field drawn in its own language: it stays a JSON string. Left for #780, which asks whether a resource opens to its definition inside Study
- A formatter for SQL or page code (ADR 0031 keeps formatters on the server)
- The rows of Steps and their colours (#773, pull request #784)
- `ReportSource.tsx`, which has the same missing colours on another page

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Is the wrapper of a tool result shown, or the data inside it? | The data, formatted | The person asked for well formatted content; the wrapper left the data as one long line |
| 2 | Colours only, or the code editor with folding? | The code editor, read-only | The person's words |
| 3 | Does anything change on the server? | No, visual only | The person's words |
| 4 | Do long lines wrap or scroll sideways? | Wrap | The board wraps, and a prompt of thousands of characters on one line cannot be read. The issue suggested dropping it; told to the person, who agreed to the structure |
| 5 | Two editors on one page? | Yes, on this page | A step has two contents; recorded as an exception in the Decision log of the Study brief |
| 6 | A size limit? | None | Colouring 200,000 characters, the most a result keeps, took 40 ms with the highlighter in use today; the editor draws only the lines near the view |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `packages/ui` | The code editor cannot wrap long lines | `.agents/skills/ui/SKILL.md`, `docs/decisions/0012-helios-ui-component-library.md` |
| `apps/web/src/pages/study` | The two boxes of the picked step | `docs/design/modules/13-study/brief.md` |
| `docs/design/modules/13-study/brief.md` | One Decision log row | itself |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-step-content-as-code` | The content of a step reads as code, read-only | 2 |

## Design gaps recorded

None. The boards draw the boxes in one colour and without folding; the person decided the editor, so it is a Decision log row and not a pending row. `ROADMAP.md` does not change: this is an issue outside the roadmap. The pull request carries `Closes #775`.

## Open questions

None.
