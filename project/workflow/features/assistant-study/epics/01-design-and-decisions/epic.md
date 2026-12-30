# Epic 01 · Design and decisions

Feature: `assistant-study` · Status: see `state.json`

## Goal

The Study module exists in the design of the product: its three boards are in the canvas "Titration · conversation first" with the states the proposal did not draw, its design brief says what each screen is, a decision record says why this record may hold content, and the roadmap has its row.

## Why this is one testable unit

A person opens the canvas and the documents and sees the three screens, the missing states and the decision, with no code involved.

## Start

No server is needed. Open the canvas https://claude.ai/artifact/DgqrKKYf5xFRdbMAXcgBBm and the files under `/home/andres/Helios/titration/.claude/worktrees/assistant-study/docs/`.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line.

### S1 · The boards are in the product canvas

- Given: the canvas "Titration · conversation first"
- When: it is opened and the row "Study" is found
- Then: it shows Study, one Conversation and one question as approved on 2026-12-21, plus the record off, empty and error states and the lane of an agent the Assistant handed work to

### S2 · The decision is written

- Given: `docs/decisions/README.md`
- When: the newest record is opened
- Then: it says the record of Study is the one place that holds content, that logs and traces stay content-free, and that no outside product is used

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-boards-and-design-brief` | M | none | The Study boards and the design brief |
| `02-decision-record-and-roadmap` | S | none | The decision record and the roadmap row |
