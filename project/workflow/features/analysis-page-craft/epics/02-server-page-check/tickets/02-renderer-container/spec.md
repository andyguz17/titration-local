# Ticket 02 · The renderer container in the stack and in the deploy

Feature: `analysis-page-craft` · Epic: `02-server-page-check` · Size: M · Depends on: `02-server-page-check/01-adr-server-page-check`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `.agents/skills/aspire-apphost/SKILL.md`, `apphost/apphost.cs`, `apphost/README.md`
- `infra/compose/compose.yaml` (the `assistant` profile, the single `stack` network), `infra/compose/README.md`
- `.github/workflows/ci.yml` (the `frame` job pins `mcr.microsoft.com/playwright:<version>-noble` to the lockfile)
- `docs/decisions/0029-analysis-blocks-as-limited-processes.md` point 6 (seccomp, user namespaces under Docker)
- `/home/andres/Helios/titration/.claude/workflow/stack.py` and `state.js` are local tooling: report any port the slot shift must learn, do not edit them

## Requirement

A container named `page-renderer` runs a headless Chromium that the assistant service can connect to. It starts with the Assistant (opt-in, ADR 0016) under Aspire and in the `assistant` profile of the Compose stack.

First prove whether the stock Playwright image, at the version the lockfile pins, starts its browser server with no outbound network. If it does, use the stock image. If it does not, add a thin image (a Dockerfile only, no service code of ours) under `infra/` built by the release, and say so in the report.

## Acceptance

Observable statements; the validator checks them from the outside.

1. With the Assistant enabled the stack has a running `page-renderer` container; without it there is none.
2. The container is attached only to an internal network that has no route out, shared with the assistant service alone; from inside it a request to titration, HFS, mcp, postgres or the internet fails.
3. It has a memory limit, a CPU limit, `init`, no secrets in its environment and Chromium's sandbox on (a seccomp profile for this container only if Docker's default blocks it).
4. The assistant's `/health` reports the renderer as reachable or not, and the service starts when it is not.
5. `apphost/README.md` and `infra/compose/README.md` each have its row with its fixed port; `docker compose --profile assistant config` is valid.

## Constraints

- The Playwright version is one fact: the lockfile's. The image tag follows it the way CI's `frame` job does.
- No identity, no volume with data, no published port in Compose.
- Every workspace starts under Aspire (AGENTS.md rule 14); `pnpm dev` keeps working without the container.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Driving the browser or rendering a page (ticket 03).
- A new workspace under `services/`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
