# Epic 06 · The connector for an outside agent

Feature: `assistant-study` · Status: see `state.json`

## Goal

An agent outside the product, such as Claude or ChatGPT, can be connected to the installation and read the same record the screens read: the insights of a period, the Conversations, one Conversation and one question with its content. Study shows the address and how to connect.

## Why this is one testable unit

A person copies the address from Study, calls it with a Model Context Protocol client from the outside and gets the same Conversations the page lists.

## Start

`python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-study up`. Ready when: GET http://localhost:5474 answers 200 and GET http://localhost:3300/health answers 200 with `study.record` `"on"`.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line.

### S1 · The connector lists its tools

- Given: the address http://localhost:5474/api/assistant/study/mcp
- When: a Model Context Protocol client asks for the list of tools
- Then: four tools, all read-only

### S2 · The agent sees what Study sees

- Given: a conversation flagged in Study
- When: the client calls the tool that lists Conversations
- Then: the same conversation is in the answer

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-connector-endpoint` | M | `04-insights/02-insights-in-reads` | The read-only connector |
| `02-connect-an-agent` | S | `06-connector/01-connector-endpoint`, `05-screens/02-study-page` | "Connect an agent" on Study |
