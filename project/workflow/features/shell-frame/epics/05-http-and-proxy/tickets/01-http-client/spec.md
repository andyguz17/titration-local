# Ticket 01 · HTTP client

Feature: `shell-frame` · Epic: `05-http-and-proxy` · Size: M · Depends on: `01-app-foundation/02-test-runner`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` (Scope: layers, `services/http/`; Contracts: HTTP client; States: Error)
- `/home/andres/Helios/titration/.claude/workflow/features/shell-frame/brief.md` (decisions 2 and 3)
- `AGENTS.md` (rules 11, 12, 13)
- `.agents/skills/backend/SKILL.md` "Logging and observability" (correlation id conventions used by the services; match the header name the assistant service reads, if it reads one)
- `services/assistant/src/` for the correlation header the service expects (grep `correlation`), if any
- `apps/web/src/stores/` (layer conventions so far)

## Requirement

`apps/web/src/services/http/` holds the single HTTP client of the app, written over the native `fetch`. `createHttpClient({ baseUrl, fetch? })` returns an object with `get<T>(path, init?)`, `post<T>(path, body?, init?)`, `put`, `patch`, `delete`, and `use(interceptor)` where an interceptor is `{ request?: (req: HttpRequest) => HttpRequest | Promise<HttpRequest>; response?: (res: HttpResponse) => HttpResponse | Promise<HttpResponse> }`; request interceptors run in registration order before the call, response interceptors in registration order after it. Every request carries an `x-correlation-id` header, a UUID generated per request unless the caller set one. Any failure becomes one `HttpError` of shape `{ kind: "network" | "http" | "parse" | "aborted", status?: number, message: string, correlationId: string }`: a thrown `fetch` is `network`; a non-2xx status is `http` with `status` and the body's `message` if JSON, else the status text; a 2xx with a body that is not valid JSON when JSON was expected is `parse`; an `AbortError` is `aborted`. No retry, no timeout policy. `services/http/index.ts` exports `createHttpClient`, the types and one configured instance `assistantHttp = createHttpClient({ baseUrl: "/api/assistant" })`. The services layer never imports React; pages never import `services/http` (only stores do), enforced by extending the boundary test from `02-navigation/01-route-table` with the rule "no file under `src/pages/` imports from `services/`".

## Acceptance

1. Given a mocked `fetch`, when `get("/health")` runs, then `fetch` is called once with `/api/assistant/health` and an `x-correlation-id` header matching a UUID (unit test).
2. Given two request interceptors that append to a header, when a request runs, then the header shows both in registration order; the same for two response interceptors (unit test).
3. Given a 404 with JSON `{ "message": "Not here" }`, when a request runs, then the promise rejects with `{ kind: "http", status: 404, message: "Not here", correlationId }` where `correlationId` equals the request header (unit test).
4. Given `fetch` rejecting with a `TypeError`, when a request runs, then the error has `kind: "network"`; given an `AbortError`, `kind: "aborted"`; given a 200 with the body `not json`, `kind: "parse"` (unit tests).
5. Given the source tree, when the boundary test runs, then no file under `src/pages/` imports from `src/services/` and no file under `src/services/` imports `react` (test).
6. Given `apps/web/src/services/http/`, when it is listed, then it has the client, the error type, the interceptor types and tests, and `index.ts` exports `assistantHttp`.

## Constraints

- Native `fetch` only; no axios, ky or RxJS (decision 2). Inject `fetch` for tests; default to `globalThis.fetch`.
- The error type is the only error the layer throws; never rethrow raw `Response` or `TypeError`.
- Nothing calls the client at runtime in this feature; `assistantHttp` is exported and tested, not used (the brief: "exercised by tests only").
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Retries, timeouts, auth headers, response caching, any real endpoint, a `services/assistant/` resource module.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check`, `test` and `build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
