# Ticket 01 · The local stack shows HIE a folder of the checkout

Feature: `loads-through-hie` · Epic: `02-local-loads` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 13, 14)
- `.agents/skills/aspire-apphost/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/loads-through-hie/brief.md`
- `apphost/apphost.cs` (resource `hie`, its bind mount of `hie/hie.yaml` and its volume)
- `apphost/README.md` (the HIE resource)
- `apphost/hie/hie.yaml`

## Requirement

Under Aspire, the engine sees the folder `apphost/hie/samples` of the checkout as `/samples`, so a file written on the developer's machine can be the folder of an HIE folder source without copying anything into the container. The folder exists in a fresh checkout and its contents are never committed.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the stack up and a file `apphost/hie/samples/x/a.ndjson` written on the host, when `POST /api/sources/test` is sent to HIE with `{"source":{"type":"folder","path":"/samples/x","pattern":"*.ndjson"}}`, then the answer has `"reachable":true` and `"objects":1`.
2. Given a folder source created on `/samples/x`, then HIE loads the file and reports its records as sent (the mount lets the engine do whatever it does to a file it has read).
3. `git status --short` shows nothing for files written under `apphost/hie/samples`, and a fresh checkout has the folder.
4. The Compose stack is untouched (`docker compose -f infra/compose/compose.yaml config -q` with the password variables set still passes).

## Constraints

- The folder is the same in every worktree (`apphost/hie/samples` relative to the apphost), so a slot's stack sees its own worktree's folder; no new port, parameter or volume.
- The port-shift of the local workflow edits `apphost/apphost.cs` by pattern; keep the HIE endpoint line's shape (`WithHttpEndpoint(port: 5171, targetPort: 8090, name: "http")`).
- `apphost/README.md` documents the folder next to the HIE resource (rule 13).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- An upload area in the product (issue #428).
- Anything in `infra/compose` or the deploy.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `dotnet build apphost/apphost.cs` (or the check the aspire-apphost skill names) and `pnpm --filter @titration/titration check` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
