# Ticket 02 · Shell canvas v16: the Question in a simple turn

Feature: `conversation-order-and-scroll` · Epic: `01-design-folded` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 4, 8, 9, 10, 13)
- `.agents/skills/mockup-artboards/SKILL.md`, `docs/design/mockups/artboard-contract.md`
- `docs/design/mockups/shell/build_shell.py` (the working-state section: `wk_turn`, `wk_screen`, `wk_composer`, `tr_done`, `turn_answer`, `WK_DONE`, `b_wk_trace`, the `files` and board rows at the tail; the `CSS` block with `.as-q`, `.as-a`, `.ts`, `.tr`)
- `.claude/workflow/features/conversation-order-and-scroll/proposal.py`: `b_answered_answer` (the two turns: texts, trace labels, status line) is the reference; this ticket draws them on the Shell's own library page (`wk_screen`), not on the Analysis editor
- `docs/design/modules/00-shell/brief.md`, artboards S4f–S4l

## Requirement

The Shell generator writes one more artboard on the library page with the dock open, as the S4f–S4l working-state artboards are drawn, and registers it in `canvas.json`:

- `Assistant-Question.dc.html` (S4m): two turns. The first: person's question "Which service lines drive the September rise?", trace line "Worked for 9 s · 3 steps", the Assistant's question as an `as-a` paragraph ("Two service lines were renamed in September: Hospital Medicine now also holds what was Internal Medicine. Count them as one line for the whole quarter, or keep both names as the data has them?"), the person's answer "Count them as one" as an `as-q` line, then the answer of `turn_answer(3)` (text, table, sources line). The second: "Compare Oncology with Surgery", trace line "Worked for 4 s · 1 step", the Assistant's question as `as-a` ("Surgery has two cost centers in the data, inpatient and day surgery. Compare both together, or only inpatient Surgery?"), then the status line `<p class="ts">Stopped · not answered</p>`. No framed card in either turn. Composer with Send.

The artboard goes in the Assistant working-state row after `Assistant-Trace`, frame title:

- `S4m · A Question outside a Plan, answered: it reads as an exchange in the thread (the question as Assistant text, the answer as the person's line); a turn stopped before the answer reads Stopped · not answered`

`canvas.json` ends with 20 boards. Generated files and `canvas.json` are copied back to `docs/design/mockups/shell/`. No CSS changes: the Analysis artboards (which load the Shell generator) must not change.

The published canvas at https://claude.ai/artifact/EdkVcxc2YNkMpsRNzzQBdQ is updated by the orchestrator with the Artifact tool once this ticket is validated: the full set of 20 artboards and `canvas.json`, same URL. The ticket delivers the sources.

## Acceptance

1. `python3 -I docs/design/mockups/shell/build_shell.py <root>` prints `written [...]` with `Assistant-Question.dc.html`; `check_dc.py <root>` reports `OK` for 20 artboards.
2. `diff -r <root>/project docs/design/mockups/shell -x build_shell.py -x __pycache__` prints nothing; regenerating Analysis into another root and diffing against `docs/design/mockups/analysis` prints nothing either (the Shell change leaks nothing).
3. `Assistant-Question.dc.html` contains `Count them as one`, `Stopped · not answered`, `Worked for 9 s · 3 steps`, `Worked for 4 s · 1 step`, and no `tn-proposal`.
4. `canvas.json` has 20 boards and `pages: []`.

## Constraints

- Tokens only, never hex. Sample data is Northgate Health, Q3 2026.
- Vocabulary: Assistant, Conversation; never "chat" in new copy.
- Do not change the existing 19 Shell artboards.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Analysis-specific artboards of ticket 01.
- The briefs and `03-artifacts.md` (ticket 03). Publishing (the orchestrator).
- Anything about scrolling (feature `frame-scroll`).

## Definition of done

- Acceptance 1–4 hold from the worktree root.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
