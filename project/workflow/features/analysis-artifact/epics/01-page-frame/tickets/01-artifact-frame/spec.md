# Ticket 01 · The frame a page runs in

Feature: `analysis-artifact` · Epic: `01-page-frame` · Size: L · Depends on: none

## Read first

- `docs/modules/02-analysis/analysis-artifact/brief.md` (the feature)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (the contracts of this ticket come from it)
- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `apps/web/README.md`, `apps/web/vite.config.ts`, `apps/web/Caddyfile`, `apps/web/Dockerfile`
- `.github/workflows/ci.yml` (the `changes` filters and the `web` job)
- `.claude/workflow/features/analysis-artifact/council/2026-11-23-assistant-written-page.md` in the main checkout, sections "Rebuttals" (Robustness) and "Round three"

## Requirement

Use case: **ShowPageInFrame**. `apps/web` gains a second HTML entry, `artifact-frame.html`, and a host component that shows it in `<iframe sandbox="allow-scripts">` (no other sandbox token). Code under `apps/web/src/artifact-frame/`.

Inside the frame: React, the module `@helios/ui/page` (ticket `02-page-kit`; until it exists, an empty module of that name) and a JSX compiler (Sucrase, a new dependency of `apps/web`). The frame receives a page's source by message, compiles it, resolves its imports only to `react` and `@helios/ui/page`, renders its default export inside a transition, and reports back. The app's theme (light or dark) is passed in and applied.

Messages, the only link between app and frame:

| Direction | Message | Carries |
|---|---|---|
| app → frame | `load` | `revision`, `source`, `theme`, `newCalculations` (names) |
| app → frame | `result` | `requestId`, `status` (`loading`, `ok`, `failed`, `none`), `rows`, `rowCount`, `reason`, `details`, `dataAsOf` |
| frame → app | `ready` | nothing; the frame can take a `load` |
| frame → app | `rendered` | `revision` |
| frame → app | `failed` | `revision`, `kind` (`compile`, `import`, `render`), `line`; never a message text or a value |
| frame → app | `request` | `requestId`, `name`, `parameters`, `refresh` |

The host validates every message from the frame (shape and source window) and ignores anything else. It exposes to its parent component: the state (`loading`, `rendered`, `failed` with kind and line, `hung`), and the stream of `request` messages with a way to answer them.

Hung: the host writes a mark for `(analysis id, revision)` in the browser's storage before it sends `load` and clears it on `rendered` or `failed`. With no report after 10 seconds the state is `hung` and the frame is removed. A revision whose mark is still there when the page is opened again is not loaded: the state is `hung` at once.

Policies: the frame document carries a content security policy of `default-src 'none'` plus what its own scripts, styles and fonts from the app's build need, and nothing else. The app answers with a `Content-Security-Policy` header that restricts `frame-src` to itself, in `apps/web/Caddyfile` and in the dev server. If the frame's assets need cross-origin headers to load, they are added in both places.

A suite that drives real browsers, `pnpm --filter @titration/web test:frame` (Playwright Test, a new dev dependency; Chromium, Firefox and WebKit projects), runs against the built app and is not part of `pnpm test`. A CI job `frame` runs it on the three browsers only when `apps/web/src/artifact-frame/**`, `apps/web/artifact-frame.html`, the suite's folder, `apps/web/Caddyfile` or `packages/ui/src/page/**` change (a new `changes` filter).

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the built app, when the suite runs, then on every browser a page whose source imports `AnalysisPage` from `@helios/ui/page` and returns it with a title is shown and the host state is `rendered` with that revision.
2. Given a page whose code calls `fetch` to any address, adds an `<img>` from another site, sets `location.href` to another site, calls `window.open`, submits a form, or reads `parent.document`, `document.cookie` or the storage of the app, then each attempt fails or returns nothing, no request leaves the browser for another site, and the frame still shows the page.
3. Given a page with a syntax error on line 3, then the host state is `failed` with kind `compile` and line 3; with `import x from "lodash"`, kind `import`; with a component that throws while rendering, kind `render`.
4. Given a page whose component never finishes rendering, then after 10 seconds the host state is `hung` and the frame is gone; after a reload the same revision is `hung` at once without being loaded, and a higher revision is loaded.
5. Given a message to the app that is not one of the three frame messages, or that comes from another window, then the host ignores it.
6. The built `dist` holds `artifact-frame.html`; a response of the app carries `frame-src` in its `Content-Security-Policy` header.
7. `pnpm --filter @titration/web test` does not run the browser suite; the CI workflow has a job `frame` gated by its own filter.

## Constraints

- The sandbox attribute is exactly `allow-scripts`. Never `allow-same-origin`, `allow-popups`, `allow-forms` or `allow-top-navigation`.
- The frame never receives a token, an identity header or the Organization id.
- Errors cross the boundary as a kind and a line only (ADR 0035 point 4): no message text, no value from the data.
- The `<iframe>` element is the one hand-written element this feature adds to `apps/web`; state it in the report as the exception the `ui` skill asks for.
- The suite's hung case uses a component that never finishes (for example one that suspends for ever), never a `while (true)`: an endless loop would freeze the test's own browser.
- Name in the report how the compiled module is evaluated and which source expressions of the frame's policy that needed.
- Tests here guard a rule of an ADR and a contract between two workspaces (AGENTS.md rule 20).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Asking titration for a calculation: the host only hands the `request` messages to its parent (`05-panel/02-live-fill`).
- The panel around the frame and the fallback screen (`05-panel`).
- Refusing loops or `async` in a page: that is the write door (`02-analysis-model/03-write-page`).
- A separate site for the frame (ADR 0035, reopened with playbooks).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
