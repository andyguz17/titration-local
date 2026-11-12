# Ticket 01 · Streaming in the HTTP client

Feature: `assistant-connection` · Epic: `02-web-connection` · Size: M · Depends on: `01-contract-and-service/01-contract-adr`

## Read first

- `docs/decisions/0013-web-app-architecture.md` (one fetch wrapper, the error shape, `x-correlation-id`)
- `docs/decisions/0015-assistant-contract.md` (Events, Headers)
- `AGENTS.md` (rules 2, 11, 12)
- `.agents/skills/ui/SKILL.md`
- `apps/web/README.md` (layers; `services/` never import React)
- `apps/web/src/services/http/client.ts`, `apps/web/src/services/http/index.ts`, their tests
- `apps/web/src/shell/boundary.test.ts`

## Requirement

The one fetch wrapper learns to read a Server-Sent Events response, so `services/assistant` can consume turn streams without a second HTTP path.

- `createHttpClient` gains `stream(path, { method, body, headers, signal })` returning an `AsyncIterable<{ event: string; data: unknown }>`: it sends the request with `Accept: text/event-stream`, the same default headers as `request` (`x-correlation-id` generated per call, JSON body), parses the body incrementally (`event:` and `data:` lines, blank-line delimited, multi-line `data` joined, `data` parsed as JSON), yields each event in order, and ends when the response ends. Events without an `event:` name are yielded with `event: "message"`.
- Before the first byte, a non-2xx response or a network failure throws the client's normalized error (`{kind: http|network|aborted|parse, status?, message, correlationId}`), with `code` added from the JSON error body when it has one. An abort through `signal` ends the iteration with the `aborted` kind thrown.
- The response's `X-Correlation-Id` header is exposed on the error and on the iterable (`correlationId` property) so the store can log nothing but still show it on a failed turn when needed.
- No React, no store import; `boundary.test.ts` still passes.

## Acceptance

1. Unit tests with a stubbed `fetch` and `ReadableStream`: a body with three events (`turn`, `text` ×2 split across chunks mid-line, `done`) yields four events with parsed `data` in order; a `data` value that is not JSON throws `parse`; a 503 with `{code, message, correlationId}` throws `http` with `code` and `correlationId`; aborting the signal mid-stream throws `aborted`.
2. `request` keeps its tests green; the correlation header is sent on `stream` calls.
3. `pnpm --filter @titration/web check` and `test` are green.

## Constraints

- One HTTP client (ADR 0013); no `EventSource` (it cannot send headers or a body), no new dependency.
- Nothing logged in the browser (rule 12).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The assistant service functions and the store (ticket 02); any UI.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No logs (no protected health information, no secrets).
- Nothing committed; the report lists the files touched.
