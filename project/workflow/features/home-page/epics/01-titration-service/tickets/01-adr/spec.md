# Ticket 01 · ADR for the titration service

Feature: `home-page` · Epic: `01-titration-service` · Size: S · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/home-page/brief.md` (sections "Decisions from the briefing" and "Contract")
- `docs/modules/01-home/home-page/brief.md`
- `AGENTS.md` (rules 3, 4, 8, 13)
- `docs/decisions/0000-template.md`, `docs/decisions/0004-services-one-folder-each.md`, `docs/decisions/0005-cqrs-and-clean-boundaries.md`, `docs/decisions/0013-web-app-architecture.md`, `docs/decisions/README.md`

## Requirement

Record the architecture decisions of the briefing so every later module builds on them:

- New `docs/decisions/0014-titration-service.md` from the template, Status Accepted, Date 2026-10-20. Decision:
  - `services/titration` is the product's own backend (Home, Tasks, Reports, Analyses and the rest of the hospital's work). Data (Sources, Transforms) comes from an external HIE service and Explore from HFS; Titration reaches both through adapters in Infrastructure.
  - Runtime .NET 10, CQRS with clean architecture: projects `Titration.Domain`, `Titration.Application` (queries, commands, handlers, the interfaces it needs), `Titration.Infrastructure` (implementations: sample readers now, adapters and persistence later), `Titration.Api` (minimal API endpoints, composition root), `Titration.Tests`. Dependencies point inward; feature folders inside each project.
  - Shared Aspire defaults live in `services/ServiceDefaults` (health, telemetry, logging); `services/mcp` may adopt it later.
  - Contract between services and the web app: the service publishes an OpenAPI document at build time; `apps/web` generates its TypeScript types from it at build time; generated files are never committed.
  - Across the boundary the service sends meaning, never presentation: display texts, a closed `tone` enum (`neutral`, `accent`, `ok`, `warn`, `danger`), lifecycle states, ISO 8601 times, navigation targets as Shell entry id plus item id. The web owns one exhaustive tone-to-component map and renders an unknown value as `neutral`.
  - Phase-1 answers are in-memory samples behind Application interfaces; each sample's file names what replaces it.
  - Alternatives considered: NestJS (shared TypeScript types, but the team wants .NET for the domain backend), hand-written types on both sides (drift found only on the page), colours or status-to-colour maps from the service (breaks themes, grows with every kind).
- `docs/decisions/0004-services-one-folder-each.md`: edit in place (rule 4) so the services list names `titration` (.NET 10, the product's backend, see ADR 0014).
- `docs/decisions/README.md`: add 0014 to the index; remove the "Contracts between services and the web app" open question, pointing to ADR 0014.

## Acceptance

1. `docs/decisions/0014-titration-service.md` exists with the template's sections and Status Accepted.
2. It states .NET 10, the five project names, OpenAPI with generated web types, the five tone values, and the HIE and HFS adapters.
3. ADR 0004 mentions `titration` and ADR 0014.
4. `docs/decisions/README.md` lists 0014 and no longer lists the contracts question as open.

## Constraints

- English, short, no versioned copies (rules 4, 8, 13). Vocabulary rule 9 (Organization, receiving).
- Only these three files change.

## Out of scope

- Any code. Changing ADR 0011 or 0013.

## Definition of done

- The three files read correctly and link to each other.
- Nothing committed; the report lists the files touched.
