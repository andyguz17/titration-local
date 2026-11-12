# Epic 01 · The design carries the decisions

Feature: `code-editor-assist` · Status: see `state.json`

## Goal

The decisions taken on the proposal canvas "Analysis · proposal 2026-11-10 · code editor" live in the repository: an ADR for the code service, the Analysis canvas sources and brief with the editor as agreed, and the design system with the new syntax colours.

## Why this is one testable unit

A person opens the Analysis canvas and the Analysis brief and finds the Format button, the problems, the suggestions, the editing help and the palette, and finds the ADR in `docs/decisions/`. No code is needed to check it.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py code-editor-assist up
```

Run it from the worktree `/home/andres/Helios/titration/.claude/worktrees/code-editor-assist`. Open: https://claude.ai/artifact/HPqdZsw4memrem9SJnHWx6 (the Analysis canvas) and the files under `docs/`. Ready when: the orchestrator has published the regenerated artboards to that URL. No stack is needed for this epic.

## Scenarios

### S1 · The canvas shows the editor as agreed

- Given: the Analysis canvas is open
- When: the person looks for the artboards whose names start with "Code-"
- Then: nine artboards exist (`Code-Format-States`, `Code-Palette`, `Code-Palette-Dark`, `Code-Problem-Hover`, `Code-Problem-Actions`, `Code-Problem-Python`, `Code-Suggestions`, `Code-Suggestions-More`, `Code-Editing-Help`), every editor bar on the canvas shows Copy then Format, keywords are blue and strings warm, and no artboard shows a chart spec as JavaScript

### S2 · The brief and the ADR say why

- Given: the repository at the feature branch
- When: the person opens `docs/design/modules/02-analysis/brief.md` and the newest file in `docs/decisions/`
- Then: the brief's Decision log has a row dated 2026-11-10 naming Format, problems, suggestions, editing help and the palette; the ADR is titled "Code service" and states that code delivered by the Assistant is formatted by a deterministic piece and code typed by a person is saved as written

### S3 · The proposal canvas is gone

- Given: epic 01 is done
- When: the person opens https://claude.ai/artifact/4sEAxUzohDosJzTsDDU9c9
- Then: the page no longer exists

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-code-service-adr` | S | none | One ADR records the code service and the formatting rule |
| `02-fold-canvas-and-brief` | M | none | Mockup sources, tokens, brief and registry carry the agreed editor |
