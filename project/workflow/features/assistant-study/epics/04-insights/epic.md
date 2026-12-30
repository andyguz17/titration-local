# Epic 04 · Insights

Feature: `assistant-study` · Status: see `state.json`

## Goal

The product notices by itself what deserves a look. Six fixed rules flag questions, in three levels of urgency, and the reads say what each found, in how many Conversations, what it cost and which rule flagged it.

## Why this is one testable unit

The same addresses of epic 03 now carry the insights; a person reads them with curl, and a rule can be checked against a Conversation made on purpose.

## Start

`python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-study up`. Ready when: GET http://localhost:5474 answers 200 and GET http://localhost:3300/health answers 200 with `study.record` `"on"`.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line.

### S1 · The period says what needs attention

- Given: questions asked today
- When: `curl -s "http://localhost:3300/study/period?range=7d"`
- Then: it holds six insights, each with its urgency, its rule in words, the Conversations it touches and the questions it flags

### S2 · A slow question is flagged

- Given: a question that took more than 3 times the usual wait of the period
- When: the period is read
- Then: the question carries the flag "Slow" and so does its Conversation

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-rules` | M | `03-reading-and-export/03-read-question` | The six rules |
| `02-insights-in-reads` | M | `04-insights/01-rules` | Insights in the three reads |
