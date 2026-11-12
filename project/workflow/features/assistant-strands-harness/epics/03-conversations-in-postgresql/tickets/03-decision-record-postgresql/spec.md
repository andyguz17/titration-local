# Ticket 03 · Decision record: PostgreSQL

Feature: `assistant-strands-harness` · Epic: `03-conversations-in-postgresql` · Size: S · Depends on: `03-conversations-in-postgresql/02-postgres-conversation-store`

## Read first

- `AGENTS.md` (rules 3, 4, 8, 13, 16)
- `docs/decisions/README.md`, `docs/decisions/0000-template.md`, `docs/decisions/0010-strands-harness-for-the-assistant.md` (same format)
- `docs/decisions/0006-aspire-for-local-orchestration.md`
- `.claude/workflow/features/assistant-strands-harness/brief.md`, decision 4
- `services/assistant/migrations/`, `apphost/README.md` (as changed by tickets 01 and 02 of this epic)

## Requirement

`docs/decisions/0011-postgresql-for-service-persistence.md` exists in the ADR format (`# 0011 · <title>`, `**Status:** Proposed`, `**Date:** 2026-10-19`, the four sections, under one screen). It records: PostgreSQL is the database of the services, one database per service (`assistant` first), run as a container under Aspire locally with a fixed port and a data volume; schema changes are SQL migrations kept in the service and applied by it at start-up; every table carries the Organization id in its primary key; the Assistant's conversations are the first consumer; the service starts and degrades when the database is down. Alternatives: file or object storage for sessions (accepted as a fallback if a harness cannot use the store), an ORM-managed schema, a shared database across services. Consequences: Docker required for local runs, production hosting of PostgreSQL still to decide, test data and de-identification remain an open decision in the README.

`docs/decisions/README.md` gains the index row for 0011 and, if the README has an "Open, to be decided" list, the entry about where PostgreSQL is hosted in production is added there. `services/assistant/README.md` links the record in one line.

## Acceptance

1. Given the file, when opened, then the heading, Status, Date and the four sections are exact and the file is 70 lines or fewer.
2. Given `docs/decisions/README.md`, then a row for 0011 with the record's title and Status Proposed exists, and the open decisions list mentions PostgreSQL hosting.
3. Given `services/assistant/README.md`, then one line links to ADR 0011.
4. Given the text, then "tenant" does not appear (Organization is the word).

## Constraints

- English; facts in one line each; link to the migrations folder and the Aspire README row instead of copying them.
- Do not edit ADR 0006 or ADR 0010.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any code change; production infrastructure in `infra/`.

## Definition of done

- The record, the index row and the README link exist; `pnpm check` at the root still passes.
- No placeholder left from the template.
- Nothing committed; the report lists the files touched.
