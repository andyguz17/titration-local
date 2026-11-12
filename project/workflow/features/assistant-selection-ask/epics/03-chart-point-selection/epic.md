# Epic 03 · Chart point selection

Feature: `assistant-selection-ask` · Status: see `state.json`

## Goal

Clicking a point of the chart "Weekly pending rate" marks it with the ring and its value, as drawn in Select-Chart, and offers "Ask" next to it. Asking opens the Assistant on a new Conversation with the chip "On [W13 · 19.9% ×]" and the chart point starters; the turn carries `context.selection` with kind `chart-point`, the block id and the point as excerpt. Ctrl+I asks about the selected point, Esc and clicking elsewhere clear it, and selecting text in another block replaces it. Works on the Document and in the Editor's block detail.

## Why this is one testable unit

Everything is visible on `/analyses/tests-pending-at-discharge/document` (the chart has a seeded output with 13 weeks) and verifiable with `GET /conversations/:id`. The library already draws the ring, the label and the Ask anchor; the epic is the wiring into the registry and the Conversation.

## Start

Same as epic 01. Open: http://localhost:5184/analyses/tests-pending-at-discharge/document, scroll to "Weekly pending rate". Ready when: the chart shows a line with 13 points.

## Scenarios

### S1 · Point selected, Ask offered

- Given: the Document, Assistant closed
- When: the person clicks the point W13 of "Weekly pending rate"
- Then: the point shows a ring and the label "19.9%"; an "Ask" button with the shortcut keys appears next to it; nothing else changes

### S2 · Asking about the point

- Given: S1
- When: the person clicks "Ask"
- Then: the Assistant opens on a new Conversation; tab "W13 · 19.9%"; composer "On" + chip "W13 · 19.9%" with ×; title "Ask about this point", "Answers stay here.", starters "Explain this point", "Rows behind it", "Why it changed", "Annotate"
- When: the person clicks "Why it changed" and waits (up to 60 s)
- Then: an answer arrives; `GET /conversations/<id>` shows `context.selection` `{kind: "chart-point", id: "tests-pending-at-discharge-b6", label: "W13 · 19.9%", excerpt: "Weekly pending rate · W13 · 19.9%"}`

### S3 · Keyboard and clearing

- Given: W13 selected, Assistant closed
- When: Ctrl+I
- Then: the Assistant opens as in S2
- Given: W13 selected again
- When: Esc
- Then: ring and Ask are gone
- Given: W13 selected
- When: the person selects a sentence of "Interpretation and recommended interventions"
- Then: the chart shows no ring; the bar is under the text

### S4 · In the Editor

- Given: `/analyses/tests-pending-at-discharge/editor`, block "Weekly pending rate" open in the detail
- When: the person clicks W13, then Ask
- Then: as S2

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-chart-point-registered` | M | epic 01 `04`, epic 02 `03` | Chart outputs offer point selection and Ask; the selection registers with the block id; the Conversation opens about it |
| `02-chart-point-keyboard-and-clear` | S | `01` | Ctrl+I asks about the point; Esc, click-away and a text selection clear it |
