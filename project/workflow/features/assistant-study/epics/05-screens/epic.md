# Epic 05 · The screens

Feature: `assistant-study` · Status: see `state.json`

## Goal

A person opens Study from the menu, sees what needs attention this week by urgency, picks an insight and sees where it happened, opens a Conversation and sees how its context grew, opens a question and walks it step by step. Every chart answers the pointer.

## Why this is one testable unit

It is all in the browser: a person follows the flow from the menu to a step and compares each screen with its board.

## Start

`python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-study up`, then open http://localhost:5474/study. Ready when: the page shows the title "Study".

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line.

### S1 · From the week to a step

- Given: a few questions asked today, one of them with a tool that failed
- When: the person opens Study, picks an insight, opens a Conversation it flags, opens a question and picks a step
- Then: each screen follows its board; the squares of the flagged questions are lit in the colour of the urgency; the step shows what was thought, sent and returned

### S2 · The record is off

- Given: an installation with the record off
- When: Study is opened
- Then: it says the record is off and how it is turned on, as the board Study-Off draws

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-charts-in-the-library` | L | `01-design-and-decisions/01-boards-and-design-brief` | The four charts of Study in the component library |
| `02-study-page` | L | `05-screens/01-charts-in-the-library`, `04-insights/02-insights-in-reads` | The page Study |
| `03-conversation-screen` | M | `05-screens/02-study-page` | The screen of one Conversation |
| `04-question-screen` | M | `05-screens/03-conversation-screen` | The screen of one question |
