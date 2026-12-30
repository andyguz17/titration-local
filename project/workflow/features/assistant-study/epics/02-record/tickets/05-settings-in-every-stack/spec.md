# Ticket 05 · The switch and the period in every way the product is started

Feature: `assistant-study` · Epic: `02-record` · Size: S · Depends on: `02-record/01-record-store`

Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-study` (branch `feat/assistant-study`). Every path below is relative to it unless it is absolute.

## Read first

- `AGENTS.md` (rules 12, 13, 19)
- `.agents/skills/aspire-apphost/SKILL.md`
- `apphost/apphost.cs:327-379` (how an Assistant setting is forwarded)
- `infra/compose/compose.yaml:363-401`, `infra/compose/.env.example:40-75`
- `.github/workflows/release.yml:204-217, 239-414` (the settings of the deployed host)
- `docs/decisions/0025-release-deploys-to-titration-heliossoftware.md`
- `services/assistant/README.md`, Configuration

## Requirement

Carry `ASSISTANT_STUDY_RECORD` and `ASSISTANT_STUDY_RETENTION_DAYS` through the three ways the product starts. Aspire forwards them from configuration (`Assistant:StudyRecord`, `Assistant:StudyRetentionDays`) and turns the record on by default for a developer's stack. Compose reads them from `.env`, off by default, documented in `.env.example`. The release workflow writes them to the deployed host's `.env` from repository variables, so the record can be turned on for `titration.heliossoftware.com` without a change of code.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A stack started with Aspire answers `study.record` `"on"` in the Assistant's health route.
2. `docker compose config` of `infra/compose` shows both variables on the assistant service.
3. `.env.example` documents both, with their defaults.
4. The release workflow passes both to the deployed host.

## Constraints

- Settings live in GitHub, never in the repository (ADR 0025): no value for the deployed host is written in a file.
- No secret is involved.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Turning the record on for the deployed host: the product owner sets the repository variable.

## Definition of done

- `services/assistant/README.md` lists both settings.
- Nothing committed; the report lists the files touched.
