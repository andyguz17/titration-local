# Epic 03 · Reading and export

Feature: `assistant-study` · Status: see `state.json`

## Goal

The record can be read from the outside in the three shapes the screens need: a period with its figures, its questions and its Conversations; one Conversation with how its context grew; one question step by step. A Conversation can be exported as JSON lines.

## Why this is one testable unit

Four addresses of the Assistant answer JSON a person can read with curl, and one downloads a file, with no screen involved.

## Start

`python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-study up`. Ready when: GET http://localhost:5474 answers 200 and GET http://localhost:3300/health answers 200 with `study.record` `"on"`.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line.

### S1 · The period

- Given: a question asked today
- When: `curl -s "http://localhost:3300/study/period?range=7d"`
- Then: figures for Conversations, questions, failed and the usual wait, a list of questions with their wait, and the Conversation in the list

### S2 · A question, step by step

- Given: the id of the Conversation and of its question from the period
- When: the question is read
- Then: its steps come in order, each with what was thought, sent and returned

### S3 · The export

- Given: the id of the Conversation
- When: its export is requested
- Then: a file of JSON lines downloads, one line per step

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-read-period` | M | `02-record/02-model-requests`, `02-record/03-tool-calls-and-questions` | Read a period |
| `02-read-conversation` | M | `03-reading-and-export/01-read-period` | Read one Conversation and how its context grew |
| `03-read-question` | M | `03-reading-and-export/01-read-period` | Read one question step by step |
| `04-export` | S | `03-reading-and-export/03-read-question` | Export a Conversation as JSON lines |
