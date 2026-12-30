# Epic 01 · The boards of renaming

Feature: `saved-analysis-origin-and-name` · Status: see `state.json`

## Goal

The design canvas sources draw what the feature builds and no board drew: the name being edited in the header, the line for a name a sibling has, Save to Library refused for a name taken, the header of a saved analysis with no playbook and of one saved unchanged. A5 carries today's wording. The design brief and the feature brief say the same.

## Why this is one testable unit

A person opens the generated artboards in the repository (or the canvas after the orchestrator publishes it) and reads the five states and the briefs; nothing runs.

## Start

No server is needed. Open the files in `/home/andres/Helios/titration/.claude/worktrees/saved-analysis-origin-and-name/docs/design/mockups/conversation-first/project/`. Ready when: the folder lists `Saved-Opened.dc.html`.

## Scenarios

### S1 · The undrawn states are drawn

- Given: the worktree on `feat/saved-analysis-origin-and-name`
- When: the person opens the new artboards under `docs/design/mockups/conversation-first/project/`
- Then: one shows the name in a box in the header, one shows the line "Another analysis from this playbook already has that name." under it, one shows "Another analysis from this playbook already has this name. Rename this one, then save it." by Save to Library, one shows "Analysis · saved in the Library · made by the Assistant, no playbook", one shows the subtitle ending at "1.0.0"; `Artifact-Saved` (A5) reads "saved in the Library · started from the playbook" 

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-draw-rename-states` | M | none | Draw the five states, reword A5, fold into the briefs |
