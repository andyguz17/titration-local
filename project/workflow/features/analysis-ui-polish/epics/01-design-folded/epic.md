# Epic 01 · The decided states land on the official Analysis canvas and brief

Feature: `analysis-ui-polish` · Status: see `state.json`

## Goal

The repository sources of the Analysis canvas draw the block head in two lines with its decided actions, the ⋯ menu open on a clinical draft with unsaved changes, Restore confirmed in History, Deprecate confirmed on Publish, the Working copy row as pending row 109 decides, and every chart at one CSS pixel per unit. The module brief carries the decision, the pending rows and the registry say where it landed, and the official canvas shows the new version at its URL. Builders of epics 02 to 04 read design, not a session's opinion.

## Why this is one testable unit

A person regenerates the artboards from the repository and compares them with the committed sources, reads the brief's Decision log and the registry, and opens the official canvas: everything decided on the proposal canvas of 2026-11-05 is there, nothing else changed.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish`:

```sh
python3 -I docs/design/mockups/analysis/build_analysis.py /tmp/an-polish
python3 -I docs/design/mockups/check_dc.py /tmp/an-polish
```

Open: https://claude.ai/artifact/HPqdZsw4memrem9SJnHWx6 (the official Analysis canvas, published by the orchestrator after ticket 01 is validated). Ready when: the generator prints `written [...]` and every `check_dc.py` line ends in `OK`.

## Scenarios

### S1 · The sources draw what was decided

- Given: the worktree at the tip of `feat/analysis-ui-polish`
- When: the person runs the generator into a scratch folder and diffs `project/` against `docs/design/mockups/analysis/`
- Then: the diff is empty; `Workbook-Editor.dc.html` has the head in two lines (label, "Unsaved changes" when edited, then the actions row, then the title) with the actions "Remove from document" (icon), "Ask to add", "Code", "Run block" and "Block actions"; `Workbook-Editor-Actions.dc.html`, `History-Restore.dc.html` and `Publish-Deprecate.dc.html` exist and read as the proposal's H2, R1 and R2; the chart in `Workbook-Document.dc.html` is 1000px wide and 200px tall with 10px axis labels; `History.dc.html` no longer says "Autosaved".

### S2 · The official canvas shows the new version

- Given: ticket 01 validated and the orchestrator's publish done
- When: the person opens the official Analysis canvas
- Then: a new last row "Polish decided 2026-11-05" holds the three new artboards; the Editor artboards show the two-line head; the Document's chart has labels the size of the body text; the canvas has the previous count of artboards plus three.

### S3 · Brief, pending rows and registry agree

- Given: ticket 02 done
- When: the person reads `docs/design/modules/02-analysis/brief.md`, `docs/design/05-pending.md` and `docs/design/03-artifacts.md`
- Then: the brief's Design line names the new version and count; the artboards table has the three new rows; the Decision log has a 2026-11-05 row naming the block head, the confirmation boxes and the chart scale; row 16 is "in progress" naming what was drawn and what remains; row 109 no longer says `History.dc.html` reads "Autosaved"; the registry's Analysis row says the new version with a dated line on what changed.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-analysis-canvas-sources` | M | none | Generator and sources: two-line block head, three new artboards, charts at scale, Working copy row |
| `02-briefs-and-registry` | S | `01-design-folded/01-analysis-canvas-sources` | Brief walkthrough, artboards table and Decision log; rows 16 and 109; registry |
