# Epic 04 · Conversation marker

Feature: `assistant-selection-ask` · Status: see `state.json`

## Goal

A block that has Conversations started from a selection in it shows "✦ N" at the right edge of its row in the Editor list and next to its title in the Document; the marker is filled while the Conversation open in the Assistant is about that block. Clicking it opens the Assistant on All conversations grouped "On <block title> N" first and "Elsewhere" after, so the person finds the Conversation that started from a chart point days later. Blocks without Conversations show nothing; with the Assistant disabled nothing shows.

## Why this is one testable unit

Create two Conversations from selections in one block (epics 01 to 03), reload, and look at the Editor list and the Document. The count comes from `GET /conversations`, which the validator can compare with.

## Start

Same as epic 01. Open: http://localhost:5184/analyses/tests-pending-at-discharge/editor. Ready when: the block list shows nine rows.

## Scenarios

### S1 · The marker counts

- Given: two Conversations started from "Weekly pending rate" (one from W13, one from W12), none from "Interpretation and recommended interventions"
- When: the person opens the Editor
- Then: the row "Weekly pending rate" shows "✦ 2" (accessible name "2 Assistant conversations") at its right edge; the row "Interpretation and recommended interventions" shows no marker
- When: the person opens the Document
- Then: the section head "Weekly pending rate" shows "✦ 2"; after a reload it still does

### S2 · Filled while open

- Given: S1, Assistant closed
- When: the person opens one of the two Conversations about W13 from the Assistant's All conversations
- Then: the marker on "Weekly pending rate" is filled (accessible name ends with ", open"); closing that tab unfills it

### S3 · Clicking opens the grouped list

- Given: S1
- When: the person clicks "✦ 2" on "Weekly pending rate"
- Then: the Assistant opens on All conversations; the first section reads "On Weekly pending rate" with count 2 and lists exactly those two; the second reads "Elsewhere" with the rest; opening one of them shows that Conversation; pressing All conversations again shows the usual "On this analysis / Elsewhere" grouping

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-marker-on-blocks` | M | epic 02 `01` | Count per block from the summaries; marker on Editor rows and Document section heads; filled when the open Conversation is about it |
| `02-marker-opens-grouped-list` | M | `01` | Clicking the marker opens All conversations grouped on that block; the grouping resets when leaving the list |
