# Ticket 03 · OpenAPI document

Feature: `home-page` · Epic: `02-home-reads` · Size: S · Depends on: `02-home-reads/02-upcoming-and-sources`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/home-page/brief.md` (decisions 2 and 6, "Contract")
- `docs/decisions/0014-titration-service.md`
- `AGENTS.md` (rules 5, 13)
- `.agents/skills/backend/SKILL.md`
- `services/titration/README.md` and its Api project

## Requirement

The service publishes its contract, the single source of truth for the web's types:

- At runtime: `GET /openapi/v1.json` (the .NET 10 built-in OpenAPI support, no Swashbuckle).
- At build time: `pnpm --filter @titration/titration build` writes the same document to `services/titration/openapi/titration.json`; that folder is git-ignored (rule 5).
- The document describes `/health` and the four `/home/...` operations with named schemas (`AttentionItem`, `RecentItem`, `UpcomingItem`, `SourcesSummary`, `Target`, `Tone`, `Lifecycle`); enums are string enums with their kebab values; nullable `lifecycle` is marked nullable; operation ids follow the query names (`ListAttention`, `ListRecentItems`, `ListUpcoming`, `DescribeSources`).
- `services/titration/README.md` says where the document is and that the web generates its types from it.

## Acceptance

1. `GET /openapi/v1.json` answers 200 with the four `/home/...` paths and `/health`.
2. `Tone` is a string enum with exactly `neutral`, `accent`, `ok`, `warn`, `danger`; `Lifecycle` has its eight values.
3. After `pnpm --filter @titration/titration build`, `services/titration/openapi/titration.json` exists and `git status --porcelain` does not list it.
4. `pnpm --filter @titration/titration check` and `test` exit 0.

## Constraints

- No new third-party packages beyond Microsoft's OpenAPI packages.
- The answers of the four endpoints do not change.

## Out of scope

- Generating TypeScript (epic 03). Swagger UI.

## Definition of done

- A test asserts the document lists the four operations and the tone values.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
