# Epic 05 · HTTP client and Assistant proxy

Feature: `shell-frame` · Status: see `state.json`

## Goal

The app has one way to talk to a service: a single HTTP client that adds a correlation id, runs request and response interceptors and turns any failure into one normalized error. No page calls it yet; tests prove it. In development, a request to `/api/assistant/...` through the Vite dev server reaches the assistant service at the address Aspire injects (or `http://localhost:3000` without Aspire), so the browser never knows the service's URL.

## Why this is one testable unit

A person runs the test suite and reads the client's results, then starts the assistant service and the web app and sees `/api/assistant/health` answer through port 5174. Nothing requires reading code.

## Start

```sh
pnpm --filter @titration/assistant dev
pnpm --filter @titration/web dev
```

Open: http://localhost:5174/api/assistant/health. Ready when: it answers 200.

## Scenarios

### S1 · One client, one error shape

- Given: a clean install
- When: the person runs `pnpm --filter @titration/web test`
- Then: the output lists the HTTP client tests passing: correlation id header on every request, request and response interceptors run in order, a non-2xx answer becomes an error of kind `http` with the status, a network failure becomes kind `network`, invalid JSON becomes kind `parse`, every error carries the correlation id

### S2 · The proxy reaches the Assistant

- Given: the assistant service runs on port 3000 and the web dev server on 5174
- When: the person requests http://localhost:5174/api/assistant/health
- Then: the answer is 200 with the assistant's health body, and the same request to http://localhost:3000/health returns the same body

### S3 · Aspire still starts everything

- Given: `cd apphost && aspire run`
- When: the dashboard shows `web` and `assistant` running
- Then: the web app opens from the dashboard and http://localhost:5174/api/assistant/health answers 200

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-http-client` | M | `01-app-foundation/02-test-runner` | `services/http/`: `createHttpClient`, interceptor chain, correlation id, normalized error, tests with a mocked `fetch` |
| `02-assistant-proxy` | S | `01-http-client` | Vite dev proxy `/api/assistant` to the Aspire-injected URL with a local default; `aspire run` unchanged; README row |
