# Epic 01 · Design folded into the official canvases

Feature: `conversation-order-and-scroll` · Status: see `state.json`

## Goal

The Analysis canvas (v26) and the Shell canvas (v16) show the states decided on the proposal canvas of 2026-11-05: a stand-alone Question while it waits and once answered (before a waiting Plan, above a running Plan, in a simple turn, and never answered). The briefs carry the walkthrough text, the artboards rows, the States and a Decision log row each; `docs/design/03-artifacts.md` names the new versions and what changed. The proposal canvas has nothing left to say and is deleted.

## Why this is one testable unit

Someone without code knowledge opens the two canvases at their registered URLs and finds the new artboards with the texts below; opens the briefs and finds the rows. The generators regenerate the repo sources without a diff, which the validator checks by running them.

## Start

From the worktree `/home/andres/Helios/titration/.claude/worktrees/conversation-order-and-scroll`:

```sh
python3 -I docs/design/mockups/analysis/build_analysis.py /tmp/coas-analysis
python3 -I docs/design/mockups/shell/build_shell.py /tmp/coas-shell
python3 -I docs/design/mockups/check_dc.py /tmp/coas-analysis
python3 -I docs/design/mockups/check_dc.py /tmp/coas-shell
```

Open: https://claude.ai/artifact/HPqdZsw4memrem9SJnHWx6 (Analysis) and https://claude.ai/artifact/EdkVcxc2YNkMpsRNzzQBdQ (Shell). Ready when: both generators print `written [...]` and every `check_dc.py` line ends with `OK`.

## Scenarios

### S1 · The Analysis canvas shows the stand-alone Question

- Given: the Analysis canvas at its URL, version 26
- When: the person scrolls to the row titled "A stand-alone Question before the Plan"
- Then: three artboards. `Question-Waiting`: the dock shows the person's question, a trace line "Waiting for your answer" with no spinner, and as the last thing of the turn a framed card headed "Question" with the question text and two buttons, "Group by ordering unit" and "Go ahead without service line"; the composer placeholder reads "Waiting for your answer"; the page is the empty Untitled analysis. `Question-Answered`: the same turn with "Worked for 21 s · 5 steps", the question as plain Assistant text, "Go ahead without service line" as the person's line, the Assistant's intro and the Plan card with Reject / Approve plan as the last card; no framed Question anywhere. `Question-Answered-Running`: the exchange stays above the card; the card shows step 1 done and step 2 with the spinner, "Plan approved 13:02 · 1 of 5 done", one trace line under it; nothing under that line.

### S2 · The Shell canvas shows the Question in a simple turn

- Given: the Shell canvas at its URL, version 16
- When: the person finds the artboard `Assistant-Question` in the Assistant rows
- Then: two turns: one whose question was answered ("Count them as one" as the person's line under the Assistant's question text, then the answer with its table), and one that reads "Stopped · not answered" under the question text, with no framed card in either.

### S3 · The repo says the same

- Given: the worktree
- When: the person opens `docs/design/modules/02-analysis/brief.md`, `docs/design/modules/00-shell/brief.md` and `docs/design/03-artifacts.md`
- Then: the Analysis brief's Design line says version 26 and 31 artboards, the artboards table has rows A29–A31, the Decision log has a 2026-11-05 row "v5" naming the stand-alone Question; the Shell brief's Design line says version 16, the artboards table has S4m, the Decision log has a 2026-11-05 row "v16"; `03-artifacts.md` rows for Shell and Analysis say "Published v16" and "Published v26" with a dated line on what changed, and a dated note at the end says the proposal canvas "Analysis · proposal 2026-11-05" was folded and deleted.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-analysis-canvas-v26` | M | none | Generator and sources: `Question-Waiting`, `Question-Answered`, `Question-Answered-Running` in a new row; canvas republished as v26 |
| `02-shell-canvas-v16` | S | none | Generator and sources: `Assistant-Question`; canvas republished as v16 |
| `03-briefs-and-registry` | S | `01-design-folded/01-analysis-canvas-v26`, `01-design-folded/02-shell-canvas-v16` | Briefs (walkthrough, artboards, States, Decision log), `03-artifacts.md` |
