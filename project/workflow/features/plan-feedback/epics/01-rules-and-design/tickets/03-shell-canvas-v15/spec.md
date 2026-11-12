# Ticket 03 · Shell canvas v15

Feature: `plan-feedback` · Epic: `01-rules-and-design` · Size: S · Depends on: none

Done by the analyst in the planning session.

## Read first

- `.agents/skills/mockup-artboards/SKILL.md`
- `docs/design/mockups/shell/build_shell.py` (`wk_*` helpers, `b_wk_tool`, `b_wk_answered`, the `files` dict and the `R` rows)
- `docs/design/modules/00-shell/brief.md` "Artboards" S4f–S4k and "States" Loading
- `/home/andres/Helios/titration/.claude/workflow/features/plan-feedback/brief.md` (decisions 1, 4)

## Requirement

The Shell canvas shows the trace line for an ordinary turn that used tools, so the rule "one format for every turn" has an artboard outside the Plan.

- New artboard `Assistant-Trace`: left dock turn running "/do-sample list what needs attention": under the question one line with the 12 px spinner and the newest tool line ("Consulting the de-identified sample…", then the result line) in the place the working line had; the composer shows Stop. A second, answered turn on the same artboard (or a second dock) shows "Worked for 4 s · 2 steps" with the chevron, opened in place: the reasoning paragraph, then the two tool lines with their durations and an Open link, then the answer with its sources line.
- `Assistant-Thinking`, `Assistant-Tool` and `Assistant-Answered` keep their copy: the trace line in its working state is the same line they already draw; `Assistant-Answered` gains nothing but its board title says "Thought for N s when no tool ran".
- Board added to the `files` dict and the layout (row "The Assistant while it works", under `Assistant-Unavailable`), with a title that says what it decides. Sources regenerated into `docs/design/mockups/shell/`, `check_dc.py` clean, canvas republished at the same URL.

## Acceptance

1. Given the generator run into a scratch root, then `check_dc.py` prints `OK` for 19 artboards and the diff against `docs/design/mockups/shell/` is empty (Notifications excluded, it is hand-made).
2. Given `Assistant-Trace.dc.html`, then it contains one `spinner`, the text "Worked for 4 s · 2 steps", an `aria-expanded="true"` button and an "Open" link.

## Constraints

- Tokens only; the `.th`/`.wk` styles already in the Shell CSS; a new `.tr` style only if the folded line cannot be drawn with them.
- Copy from the existing working-state artboards; no new sample data.

## Out of scope

- The Plan card: Analysis canvas (ticket 02).

## Definition of done

- Sources and manifest committed on `feat/plan-feedback` as `docs(design): shell canvas v15, the trace line of an ordinary turn`; the canvas shows the new version.
