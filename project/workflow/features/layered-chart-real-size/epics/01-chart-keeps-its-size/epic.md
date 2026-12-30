# Epic 01 · The chart keeps its size at any width

Feature: `layered-chart-real-size` · Status: see `state.json`

## Goal

A person reads "How the context grew" in a wide or a narrow window with the same text size, the same lines and the same height; only the distance between points changes.

## Why this is one testable unit

Anyone can check it by opening one page and changing the width of the window.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py layered-chart-real-size up
```

Open: http://localhost:5374. Ready when: the Start page shows. The component library is at http://localhost:6206.

## Scenarios

### S1 · A wide window

- Given: a Conversation with at least two questions answered by the Assistant (ask them from Start), opened from Study
- When: the window is made as wide as the screen allows
- Then: the text inside "How the context grew" is no larger than the section title above it, the lines are thin, and the chart is as high as before widening

### S2 · A narrow window

- Given: the same page
- When: the window is made narrower little by little
- Then: the points come closer together, the text keeps its size, and no label is written over another

### S3 · Picking a point

- Given: the same page
- When: the first point and then the last point are clicked
- Then: the line and the total stand exactly on the clicked point, and the picked moment under the chart changes with it

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-draw-at-real-width` | M | none | Draw at the measured width, with labels and click areas that fit |
