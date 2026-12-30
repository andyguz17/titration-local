# Ticket 01 · The analysis, seen inside the agent

Feature: `external-agents-connector` · Epic: `05-view-in-the-agent` · Size: L · Depends on: `03-analyses/02-create-and-change`

## Read first

- `docs/modules/14-external-agents/README.md`, feature 2
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md`, points 3 and 4
- `apps/web/src/artifact-frame/` whole: the frame (`frame/main.tsx`, `frame/page-view.tsx`, `frame/compile.ts`, `frame/evaluate.ts`, `frame/calculation-bridge.ts`), its messages (`messages.ts`) and how the app hosts it (`ArtifactFrame.tsx`, `useArtifactFrameHost.ts`); `apps/web/vite.artifact-frame.ts`; `packages/ui/src/page.ts`
- `services/connector`: `create_analysis`, `change_analysis`, `open`, the door's answer type
- The facts below, taken from the MCP Apps specification (2026-01-26) and Claude's documentation on 2026-12-22

## Facts about the host

- A tool shows a view by `_meta: { ui: { resourceUri: "ui://…" } }` on its definition; the resource is read with `resources/read` and its content is `{uri, mimeType: "text/html;profile=mcp-app", text: <html>, _meta: { ui: { csp?, prefersBorder?, preferredDisplayMode? } } }`. Helpers: `@modelcontextprotocol/ext-apps/server` (`registerAppTool`, `registerAppResource`, `RESOURCE_MIME_TYPE`, `getUiCapability`), version `^1`.
- The client says it supports views in `initialize`: `capabilities.extensions["io.modelcontextprotocol/ui"].mimeTypes`. A tool must still answer meaningful `content` for clients without it.
- The view is one HTML document in a sandboxed frame. Default policy: `default-src 'none'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; media-src 'self' data:; connect-src 'none'`. **No `'unsafe-eval'`**: `new Function` and `eval` are refused. Inline scripts are allowed, so code can run by adding a `<script>` element with its text. Ship everything inside the one HTML file (scripts, styles, fonts as data); external origins are blocked.
- In the view: `import { App } from "@modelcontextprotocol/ext-apps"`; `new App({name, version}, {availableDisplayModes: ["inline", "fullscreen"]})`; `app.ontoolresult = (result) => …` receives the tool's `structuredContent`; `await app.connect()` (handlers run only after it); `app.getHostContext()` gives `theme`, `styles`, `displayMode`, `containerDimensions` (inline: width and maxHeight; fullscreen: width and height); the event `hostcontextchanged`; `app.requestDisplayMode({mode: "fullscreen"})` only inside a click handler; `app.callServerTool({name, arguments})` calls a tool of this server, and a tool with `_meta.ui.visibility: ["app"]` is hidden from the model. The SDK reports the view's size by itself. Claude clips an inline view that is taller than it allows, and a view with no height is invisible.
- Claude calls a view's tools only for a remote connector, not for a server set in the desktop app's local configuration. A result over about 150,000 characters never reaches the view.

## Requirement

A person who makes or opens an analysis from an agent that shows views sees the real page there, live, and can open it full size.

1. **The view** is a new entry built with Vite inside `services/connector/view/` into one self-contained HTML file that the connector serves as the resource `ui://titration/analysis.html`. It draws a page analysis with the same frame code the web uses: import the frame's modules from `apps/web/src/artifact-frame/frame` and the kit from `@helios/ui/page` at build time (a dev dependency of the workspace; nothing in `apps/web` or `packages/ui` changes). The one piece replaced, by a build alias, is the evaluation of the compiled page: instead of `new Function`, the compiled module is run by adding an inline `<script>` that registers it, so the view works without `'unsafe-eval'`. The page still runs with no network and no access beyond the results it is given.
2. **What it receives.** `create_analysis`, `change_analysis` (when `ready` or `not_checked`) and `open` of an analysis carry, in `structuredContent` only, a `view` object: `{analysis: {id, name, version}, source, results: {<calculation>: {status, rows, rowCount, columns, dataAsOf}}, link}`, with the rows the page shows first (the stored results, up to the page's own window). The model-facing text of the answer does not change. When `view` would take the answer over 100,000 characters, rows are cut per calculation and the view says that it shows part of the rows and offers the link.
3. **What it draws.** A header in the host's own type and colours (the analysis's name, "version N · data as of <date>", and two buttons: "Full size" and "Open in Titration"), then the page. It follows the host's light or dark theme and maps the theme tokens the page uses (`--foreground`, `--foreground-strong`, `--muted-foreground`, `--muted`, `--border`, `--background`, `--chart-1` to `--chart-6`) to Titration's own values for that theme, so a page looks as it does in Titration. Inline it shows the page up to the height the host gives, with a fade and "Full size" when there is more; full size shows it whole and scrolls.
4. **Live controls.** When the page asks for a calculation with parameters the view does not hold (a period, a selection), the view calls the app-only tool `view_results {analysis, calculation, parameters}` (reads only, hidden from the model), which answers that result. Where the host does not let a view call tools, that part of the page says "Open in Titration to change this" in place of a spinner.
5. **States.** While it waits for the tool's result: Titration's loader, moving. A page that fails to draw: one line saying the page could not be shown here, and the link. Reduced motion is honoured.
6. **Without views.** A client that did not declare the UI extension gets the tools without `_meta.ui`, and the picture of the page stays in the answer as today. With views, the picture is left out of the answer (the view replaces it) unless the status is `to_correct`.
7. **A check that it runs where it must.** A browser test (Playwright, the version of the lockfile, in the connector's own test command for it) loads the built HTML under exactly the default policy above, sends it a `view` with one calculation, and asserts that the page's text and a number from the rows are drawn and that no policy violation was reported. The connector's README says how to see the view by hand with the `basic-host` of the ext-apps repository.

## Acceptance

1. `resources/read ui://titration/analysis.html` answers one HTML document with the mime type above and no `http` reference to another origin.
2. With the UI capability declared, `tools/list` shows `_meta.ui.resourceUri` on `create_analysis`, `change_analysis` and `open`, and `view_results` is marked app-only; without it, none of that appears.
3. The browser test passes under the default policy, with no `unsafe-eval`.
4. The JSON text of an answer is the same with and without the capability, except for the picture.

## Constraints

- Nothing under `apps/web`, `packages/ui`, `services/assistant`, `services/titration`, `services/mcp` changes. If the frame's code cannot be reused without changing it, report BLOCKED with the exact module and reason; do not fork the frame.
- No number is drawn that is not in the results given.
- The built file is generated, not committed; the service's build makes it and the Dockerfile copies it.

## Out of scope

- Reports in a view. The options carousel. The small window kept open.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/connector check`, `test` and `build` are green.
- Nothing committed; the report lists the files touched.
