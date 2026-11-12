# Ticket 01 · Typed configuration and health

Feature: `assistant-strands-harness` · Epic: `01-assistant-answers` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 5, 9, 11, 12, 13, 14, 15)
- `.agents/skills/backend/SKILL.md` (typed configuration, NestJS layout, `/health`)
- `.agents/skills/aspire-apphost/SKILL.md` (secret parameters, README row)
- `services/assistant/README.md`, `services/assistant/src/main.ts`, `services/assistant/src/app.module.ts`, `services/assistant/src/health/` (controller, query, handler, module, specs)
- `services/assistant/src/app.controller.ts`, `app.service.ts`, `app.controller.spec.ts`, `test/app.e2e-spec.ts` (the generator's Hello World, to remove)
- `apphost/apphost.cs`, `apphost/README.md`
- `docs/design/modules/00-shell/brief.md`, section on the Assistant's unavailable state

## Requirement

The Assistant service reads its configuration once at start-up from the environment into a typed object that the rest of the service injects. The settings are: `ANTHROPIC_API_KEY` (optional; absent means the model is not configured), `ASSISTANT_MODEL_ID` (default `claude-haiku-5-5`), `ASSISTANT_SESSIONS_DIR` (default `.agent/sessions` relative to the service folder, git-ignored), `ASSISTANT_SKILLS_DIR` (default `.agent/skills` relative to the service folder) and `PORT` (already read, default 3000). An invalid value (for example an empty model id) fails start-up with one clear error line; an absent key does not.

`GET /health` (use case `GetHealth`, existing) now also reports `model: { configured: boolean, id: string }`. The generator's `GET /` Hello World controller, its service and their tests are removed; `GET /` answers 404.

In `apphost/apphost.cs` a secret parameter `anthropic-api-key` is declared and passed to the `assistant` resource as `ANTHROPIC_API_KEY`; `apphost/README.md` gains the row that explains it and how to set it in user secrets. `services/assistant/README.md` lists the environment variables with their defaults.

## Acceptance

1. Given the service is started with `ANTHROPIC_API_KEY` set, when `GET /health`, then 200 with `{"status":"ok","service":"assistant","model":{"configured":true,"id":"claude-haiku-5-5"}}`.
2. Given the service is started without `ANTHROPIC_API_KEY`, when it starts, then it starts, prints one warning line saying the model is not configured, and `GET /health` answers 200 with `"model":{"configured":false,"id":"claude-haiku-5-5"}`.
3. Given `ASSISTANT_MODEL_ID=claude-sonnet-5-5`, when `GET /health`, then `model.id` is `claude-sonnet-5-5`.
4. Given `ASSISTANT_MODEL_ID=` (empty), when the service starts, then it exits with a non-zero code and one line naming the invalid setting.
5. Given the service runs, when `GET /`, then 404.
6. Given `apphost/apphost.cs`, when read, then it declares a secret parameter `anthropic-api-key` wired to the `assistant` resource's `ANTHROPIC_API_KEY`, and `apphost/README.md` documents it.
7. Given `cd apphost && aspire run` with the parameter set, when the dashboard shows `assistant` Running, then `http://localhost:3000/health` answers as in 1.

## Constraints

- Decided by the person 2026-10-19: the earlier health work (PR #1, `feat/assistant-health`) was dropped and is not on `main`. Wherever this spec says "extend" the existing `GetHealth`, `src/health/`, `test/health.e2e-spec.ts` or the apphost health check, create them here instead, following `.agents/skills/backend/SKILL.md` and `.agents/skills/aspire-apphost/SKILL.md` (including `.WithHttpHealthCheck("/health")`).

- Configuration is typed and validated at the edge; no `process.env` reads outside the configuration module.
- No literal port, URL or secret in the code or the diff; the key value never appears in a log.
- Keep the ESM + TypeScript 6 NestJS setup; vitest `*.spec.ts` next to the code and `*.e2e-spec.ts` in `test/`.
- The health response keeps `status` and `service` unchanged for existing consumers (the Aspire health check and `test/health.e2e-spec.ts`).
- `.agent/` under `services/assistant` is git-ignored (add the rule to the service's `.gitignore` or the root one, whichever the repo uses for similar folders).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any Strands dependency or model call (ticket 02).
- Adding `tools` or `database` to health (epics 02 and 03).
- Changing ports or adding resources other than the parameter.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; the Hello World tests are deleted with the code.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green; `pnpm --filter @titration/assistant test:e2e` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
