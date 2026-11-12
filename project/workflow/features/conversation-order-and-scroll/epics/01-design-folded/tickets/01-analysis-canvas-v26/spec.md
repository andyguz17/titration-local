# Ticket 01 · Analysis canvas v26: the stand-alone Question

Feature: `conversation-order-and-scroll` · Epic: `01-design-folded` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 4, 8, 9, 10, 13)
- `.agents/skills/mockup-artboards/SKILL.md`, `docs/design/mockups/artboard-contract.md`, `docs/design/mockups/README.md`
- `docs/design/mockups/analysis/build_analysis.py` (the Plan section: `plan_card`, `plan_dock`, `plan_screen`, `b_blank`, `b_task`, the `rows` and `ROW_TITLES` tail)
- `.claude/workflow/features/conversation-order-and-scroll/proposal.py`: the generator of the confirmed proposal canvas; its `b_waiting`, `b_answered_plan` and `b_answered_running` are the three artboards of this ticket, composed from the Analysis generator's own helpers. Port them into `build_analysis.py`; do not load `proposal.py` from it.
- `docs/design/modules/02-analysis/brief.md`, walkthrough point 9 and the artboards table

## Requirement

The Analysis generator writes three more artboards and registers them in `canvas.json`, so the repo sources are version 26 of the canvas:

- `Question-Waiting.dc.html`: the new analysis page (Untitled analysis, no blocks, as `Create-Blank`); in the dock the person's question (`PLAN_Q`), the trace line done-style with the label "Waiting for your answer" (no spinner), then, as the last element of the turn, the stand-alone Question card: `tn-proposal` frame, head with the spark icon and "**Question**" over the line "The Assistant needs your answer before it goes on.", preview holding a `tn-plan__ask` block with the question text and two `tn-btns` buttons, "Group by ordering unit" (plain) and "Go ahead without service line" (primary). The composer placeholder reads "Waiting for your answer". The question text: "Your data can't split send-out results by service line: lab orders carry the ordering unit, not a service line. Go ahead without service line, or group by ordering unit instead?".
- `Question-Answered.dc.html`: the same page; in the dock the person's question, the trace line "Worked for 21 s · 5 steps", the question text as a plain `as-a` paragraph, the answer "Go ahead without service line" as an `as-q` line, the intro (`PLAN_INTRO`) as `as-a`, then the undecided Plan card with the footer "Nothing changes until you approve." and Reject / Approve plan. No `tn-proposal` other than the Plan card.
- `Question-Answered-Running.dc.html`: the Editor of the new analysis with blocks 1 done and 2 running (as `Workbook-Task`); in the dock the same sequence as `Question-Answered` up to the intro, then the decided Plan card with steps done, running, pending, pending, pending and the footer "Plan approved 13:02 · 1 of 5 done", then the working trace line "Block author · matching each result to the discharge time of its encounter…"; the composer shows Stop. Nothing after the trace line.

The three go in one new row after "The Plan at its end" and before "Clinical review and what the assistant reads", with the row title "A stand-alone Question before the Plan" and the frame titles:

- `2.4 Before the Plan: the Assistant asks; the Question card is the last thing in the turn, the trace line says Waiting for your answer`
- `2.4 Answered: the Question folds into the thread where it happened; the Plan card follows, newest, waiting for Approve plan`
- `2.4 Plan approved: the exchange stays above the card; the card and its trace line close the turn, nothing settled under them`

The row has two frames on the first line and one on the second (the `rows` list takes `(a, b)` pairs; use two entries, the second with `None`), heights 1000. `canvas.json` ends with 31 boards and 16 row titles. The generated `project/*.dc.html` and `canvas.json` are copied back to `docs/design/mockups/analysis/` so a regeneration produces no diff.

The published canvas at https://claude.ai/artifact/HPqdZsw4memrem9SJnHWx6 is updated by the orchestrator with the Artifact tool once this ticket is validated (the implementer has no publishing tool): the full set of 31 artboards and `canvas.json`, same URL, as the `mockup-artboards` skill says. The ticket delivers the sources.

## Acceptance

1. `python3 -I docs/design/mockups/analysis/build_analysis.py <root>` prints `written [...]` with the three new names, and `check_dc.py <root>` reports `OK` for 31 artboards.
2. `diff -r <root>/project docs/design/mockups/analysis -x build_analysis.py -x __pycache__` prints nothing.
3. `Question-Waiting.dc.html` contains `Waiting for your answer` twice (trace label and composer placeholder), `<strong>Question</strong>`, both button texts, and no `class="spinner"`.
4. `Question-Answered.dc.html` contains `Worked for 21 s · 5 steps`, `Approve plan`, exactly one `tn-proposal` opening (the Plan card) and no `<strong>Question</strong>`.
5. `Question-Answered-Running.dc.html` contains `1 of 5 done`, `Block author · matching`, exactly one `tn-proposal` opening, and the last element inside the turn is the trace line (no `as-a`, `as-q`, `ts` or `tn-proposal` after `Block author · matching`).
6. `canvas.json` has 31 boards, `pages: []`, and a note whose text is `A stand-alone Question before the Plan`.

## Constraints

- Tokens only, never hex; sample data is Northgate Health, Q3 2026; no new numbers beyond those above.
- Vocabulary: Assistant, Conversation, Plan; never "chat" in new copy (existing artboard copy is out of scope).
- Reuse the generator's helpers (`plan_card`, `tr_done`, `tr_working`, `comp_token`, `editor`, `plan_items`, `plan_running_detail`, `an_head`, `an_bar`); add no new CSS unless a class is missing, and then add it to the generator's `CSS` block.
- Do not change the existing 28 artboards.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Shell canvas (ticket 02) and the briefs (ticket 03).
- Publishing: the orchestrator does it.
- Any `.dc.html` edited by hand: everything comes from the generator.

## Definition of done

- Acceptance 1–6 hold from the worktree root.
- `python3 -I docs/design/mockups/check_dc.py <root>` is clean.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
