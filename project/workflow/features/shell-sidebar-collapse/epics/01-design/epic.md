# Epic 01 · Design: the control on the Shell canvas and in the brief

Feature: `shell-sidebar-collapse` · Status: see `state.json`

## Goal

The Shell canvas shows the sidebar's foot control in four states (expanded and collapsed, light and dark), the Shortcuts artboard lists Ctrl/⌘ B, and the Shell brief, the design system page and the artboard contract say what was decided on 2026-11-11, including that the sidebar never collapses by itself.

## Why this is one testable unit

It is checked by opening the Shell canvas and three documents; no code runs and no stack is needed.

## Start

No stack. Open the Shell canvas: https://claude.ai/artifact/EdkVcxc2YNkMpsRNzzQBdQ. Ready when: the canvas shows 22 artboards.

## Scenarios

### S1 · The four states are on the canvas

- Given: the Shell canvas is open.
- When: the person looks at the first rows: "S1 Shell light", "S2 Shell dark, rail" and the two new artboards (light rail, dark expanded).
- Then: expanded sidebars end with a thin line and a row "Collapse menu" with a panel icon; collapsed sidebars end with the same line and the icon alone, one of them with the tooltip "Expand menu ⌘B"; the light rail shows a menu entry's name as a tooltip; the menu says "Transforms", not "Mappings"; the Shortcuts artboard lists "Collapse or expand the menu". The proposal canvas `https://claude.ai/artifact/KsUj71K1yKJbrz1YhVbCJ8` no longer opens.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-brief-and-artboards` | M | none | Generator, artboards, Shell brief, design system page, artboard contract, artifacts registry |
| `02-publish-canvas` | S | `01-design/01-brief-and-artboards` | The orchestrator publishes the full Shell set as v17 and deletes the proposal canvas |
