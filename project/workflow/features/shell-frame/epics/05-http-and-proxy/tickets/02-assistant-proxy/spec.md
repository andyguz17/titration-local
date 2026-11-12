# Ticket 02 · Assistant proxy

Feature: `shell-frame` · Epic: `05-http-and-proxy` · Size: S · Depends on: `05-http-and-proxy/01-http-client`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` (Scope: "`aspire run` still starts the app, with the assistant service base URL reaching the client from the environment"; Contracts: Environment)
- `/home/andres/Helios/titration/.claude/workflow/features/shell-frame/brief.md` (decision 3)
- `docs/decisions/0006-aspire-for-local-orchestration.md`, `.agents/skills/aspire-apphost/SKILL.md` (`AddViteApp`, `WithReference` injects `services__<name>__http__0`, fixed ports, `pnpm dev` must keep working without Aspire)
- `apphost/apphost.cs` (web references assistant), `apphost/README.md`
- `apps/web/vite.config.ts`, `apps/web/README.md`, `services/assistant/README.md` (port 3000, `/health`)

## Requirement

`apps/web/vite.config.ts` configures a dev server proxy: requests to `/api/assistant` are forwarded to the assistant service with the prefix removed (`/api/assistant/health` → `<target>/health`), `changeOrigin` on. The target is read at config time from `process.env.services__assistant__http__0` (what Aspire injects through `WithReference(assistant)`); without it, `http://localhost:3000`. Nothing about the service URL reaches the browser bundle: no `VITE_` variable, no `define`, no `envPrefix` change. The app README's "Run" section documents the proxy path, the environment variable and the default, and states that production serves `/api/assistant` through the reverse proxy in front of the static build. `aspire run` keeps working without any change to `apphost.cs`; if a change is needed, stop and report.

## Acceptance

1. Given the assistant service running on 3000 and `pnpm --filter @titration/web dev` started without Aspire, when `GET http://localhost:5174/api/assistant/health` is requested, then it answers 200 with the same body as `GET http://localhost:3000/health`.
2. Given `services__assistant__http__0=http://localhost:3999` in the environment of the dev server and nothing listening on 3999, when the same request is made, then the dev server answers a 5xx (the proxy tried that target), proving the variable is read.
3. Given the built bundle (`pnpm --filter @titration/web build`), when `dist/` is searched for `localhost:3000`, `services__assistant` and `VITE_`, then nothing matches.
4. Given `cd apphost && aspire run`, when the dashboard shows `web` and `assistant` healthy, then `http://localhost:5174/api/assistant/health` answers 200.
5. Given `apps/web/README.md`, when read, then it names `/api/assistant`, `services__assistant__http__0` and the default `http://localhost:3000`.

## Constraints

- Keep `server.port` 5174 and no `strictPort` change beyond what exists (Aspire passes `--port`).
- Do not add `envPrefix` or `define` for service URLs (decision 3, alternative B rejected).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A production Caddy rule (infrastructure, when `apps/web` is deployed); the mcp service proxy; any request from the app at runtime.

## Definition of done

- `pnpm --filter @titration/web check`, `test` and `build` are green; `cd apphost && aspire run` starts and is stopped with Ctrl+C.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
