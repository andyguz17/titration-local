# Epic 02 · The record

Feature: `assistant-study` · Status: see `state.json`

## Goal

With the record on, every question a person asks leaves its whole path in the Assistant's database: each time the Assistant stopped to think with what it carried and what it thought, each tool it used with what it sent and what came back, for the Assistant and for every agent it hands work to. It is deleted after the period, and it survives the person deleting the Conversation.

## Why this is one testable unit

A person asks a question in the web and reads the result from the outside: the health route says the record is on, and the export of the Conversation (epic 03) holds every step. Until epic 03 the count of recorded questions in the health route proves it.

## Start

`python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-study up`, then open http://localhost:5474. Ready when: GET http://localhost:5474 answers 200 and GET http://localhost:3300/health answers 200 with `study.record` `"on"`.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line.

### S1 · A question is recorded

- Given: the record on
- When: the person start a new conversation and ask "How many patients are there, by gender? Answer in the conversation, with no analysis."
- Then: `GET http://localhost:3300/health` shows `study.questions` one higher than before

### S2 · The record can be off

- Given: an installation started with `ASSISTANT_STUDY_RECORD=false`
- When: a person asks a question
- Then: `GET http://localhost:3300/health` shows `study.record` `"off"` and `study.questions` unchanged

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-record-store` | L | none | The store of the record and its switch |
| `02-model-requests` | L | `02-record/01-record-store` | Every time the Assistant stops to think is recorded |
| `03-tool-calls-and-questions` | M | `02-record/01-record-store` | Tools, questions and agents are recorded |
| `04-retention-and-deleted` | M | `02-record/01-record-store` | The period, and Conversations the person deletes |
| `05-settings-in-every-stack` | S | `02-record/01-record-store` | The switch and the period in every way the product is started |
