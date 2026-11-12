# Epic 01 · Health endpoint

Feature: `assistant-health` · Status: see `state.json`

## Goal

The assistant service answers `GET /health` with 200 and a small JSON body, so a person, the Aspire dashboard or a load balancer can tell it is up without knowing anything about it.

## Why this is one testable unit

A person starts the service with the documented command and opens one URL in a browser or with curl. The answer is the whole feature.

## Start

```sh
pnpm --filter @titration/assistant dev
```

Open: http://localhost:3000/health. Ready when: http://localhost:3000/ answers "Hello World!".

## Scenarios

### S1 · Health answers ok

- Given: the assistant service is running on port 3000
- When: open http://localhost:3000/health
- Then: status 200 and the body is exactly `{"status":"ok","service":"assistant"}`

### S2 · Nothing else changed

- Given: the service is running
- When: open http://localhost:3000/
- Then: status 200 and the body is `Hello World!`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-health-route` | S | none | `GET /health` returning the fixed body, with a unit test and an e2e test |
