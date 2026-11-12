# Ticket 03 · Aspire line

Feature: `home-page` · Epic: `01-titration-service` · Size: S · Depends on: `01-titration-service/02-service-scaffold`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/home-page/brief.md`
- `AGENTS.md` (rules 13, 14)
- `.agents/skills/aspire-apphost/SKILL.md`
- `apphost/apphost.cs`, `apphost/README.md`, `services/titration/README.md`

## Requirement

`aspire run` starts `titration` with the rest of the stack:

- `apphost/apphost.cs`: `AddProject("titration", "../services/titration/<Api project>.csproj")` with its health check; the `web` resource gains `.WithReference(titration)` and waits for it, so the web receives `services__titration__http__0`.
- `apphost/README.md`: a row for `titration` (port 5162, `/health`).
- `services/titration/README.md`: mentions it starts under Aspire.

## Acceptance

1. `apphost/apphost.cs` contains the `titration` resource and the web references it.
2. The AppHost still builds.
3. `apphost/README.md` lists `titration` with port 5162.
4. Under `aspire run` (manual validation, with OviGen stopped) `titration` reaches Running and healthy.

## Constraints

- One `Add…` line per workspace; resource name is the folder name in lowercase; no literal secrets.
- Do not change other resources' ports.

## Out of scope

- The Vite proxy and any web code (epic 03).

## Definition of done

- The AppHost builds; `pnpm check` green.
- Nothing committed; the report lists the files touched.
