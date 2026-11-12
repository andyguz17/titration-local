# Ticket 02 · Analysis canvas v25

Feature: `plan-feedback` · Epic: `01-rules-and-design` · Size: M · Depends on: none

Done by the analyst in the planning session (generator, sources and the canvas publish).

## Read first

- `.agents/skills/mockup-artboards/SKILL.md`, `docs/design/mockups/artboard-contract.md`
- `docs/design/mockups/analysis/build_analysis.py` (`b_blank`, `b_task`, `rows`, `ROW_TITLES`), `docs/design/mockups/shell/build_shell.py` (the `.wk`, `.th`, `.as-stop` styles and `wk_*` helpers)
- The proposal canvas https://claude.ai/artifact/2hoG4Xvj29T7y2bZWXW6F9 (frames P1–P8, confirmed 2026-11-03) and its generator in the session scratchpad (`plan/gen.py`)
- `docs/design/05-pending.md` rows 115, 123, 124 (what the old artboards got wrong)

## Requirement

The Analysis canvas shows the Plan card as the product draws it and the trace line under it, in every state decided on 2026-11-03.

- `Create-Blank`: the Plan card (Proposal with the TaskPlan inside): header "Plan" with the spark and one sentence, "Name: Send-out results after discharge", five pending steps with their kind, footer "Nothing changes until you approve." with Reject and Approve plan. No Edit plan, no "proposes each block … accept or reject" copy. The page stays the Untitled draft with no blocks.
- `Workbook-Task` (renamed in its title to "the Plan in progress"): the same card approved (solid border, no spark), step 1 done with its check and result line and a Block 1 link, step 2 with the dock's spinner in the glyph column, pending steps with the small circle, footer "Plan approved 13:02 · 1 of 5 done", under the card the folded trace line with a chevron and the newest operation in italics, the composer with Stop; the page is the new analysis "Send-out results after discharge" with block 1 done and block 2 running ("Running · step 2 of the Plan").
- Four new artboards in a new row "The Plan while it runs": `Plan-Trace-Open` (the line opened: "Working · step 2 of 5", lines grouped under "Step 1 · …", "Step 2 · …" with durations, the current one last with a spinner), `Plan-Asking` (step 3 with the triangle and the inline question with two buttons, footer "… · waiting for your answer", line "Waiting for your answer", no spinner anywhere, composer Send, block 3 row "Question in the Conversation"), `Plan-Done` (five checks, "5 of 5 done", line "Worked for 2 min 40 s · 5 steps", the closing answer under it, five blocks in the page), `Plan-Stopped` (steps 1 and 2 done, "Stopped after step 2 of 5 · stopped" with Continue under the progress footer, line "Worked for 58 s · 2 steps", two blocks in the page).
- Row titles and board titles say what each frame decides; nowhere "chat", "Pause", "Edit plan", "delegated task".
- Sources regenerated into `docs/design/mockups/analysis/` (every `.dc.html` and `canvas.json`), `check_dc.py` clean, the canvas republished at the same URL with the full set; `canvas.json` keeps `pages: []`.

## Acceptance

1. Given the generator run into a scratch root, then `check_dc.py` prints `OK` for 28 artboards and the diff against `docs/design/mockups/analysis/` is empty.
2. Given the canvas, then `Create-Blank` has Reject and Approve plan and no Edit plan; `Workbook-Task` has one spinner (step 2) and the folded line; the row "The Plan while it runs" holds the four new artboards.
3. Given every artboard, then grep finds no "chat", "Pause", "Edit plan" or "delegated task" in the eight Plan-related files.

## Constraints

- Tokens only; classes from the bundle (`.tn-proposal`, `.tn-plan`, `.spinner`) plus the generator's own; the Shell's `.wk`, `.th`, `.as-stop` styles copied once into the Analysis CSS.
- Sample data as on the proposal canvas; nothing invented beyond it.

## Out of scope

- Report, CDS and Tasks canvases, which load this generator: their artboards do not use `b_task` or `b_blank` and are not regenerated here.

## Definition of done

- Sources and manifest committed on `feat/plan-feedback` as `docs(design): analysis canvas v25, the Plan card and its trace`; the canvas shows the new version.
