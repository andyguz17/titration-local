# Ticket 01 · List attention and List recent items

Feature: `home-page` · Epic: `02-home-reads` · Size: M · Depends on: `01-titration-service/02-service-scaffold`

## Read first

- `docs/modules/01-home/home-page/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/home-page/brief.md` (sections "Decisions from the briefing", "Contract", the sample paragraph)
- `docs/decisions/0014-titration-service.md`, `0005-cqrs-and-clean-boundaries.md`
- `docs/design/modules/01-home/brief.md`, section "Action catalog (home)"
- `AGENTS.md` (rules 2, 9, 11, 12)
- `.agents/skills/backend/SKILL.md`
- `packages/ui/src/screens/home-home-lead.screen.tsx` (titles, contexts and badges of the sample)
- `services/titration/README.md`

## Requirement

Two queries of the Home action catalog, end to end in `services/titration`:

- Domain: `Tone` (`neutral`, `accent`, `ok`, `warn`, `danger`), `Lifecycle` (`draft`, `validated`, `published`, `hook`, `deprecated`, `in-review`, `approved`, `superseded`), `Target` (`entry`, `id`), `OrganizationId`.
- Application: queries `ListAttention` and `ListRecentItems`, one handler each, each carrying the `OrganizationId`; interfaces `IOrganizationContext`, `IAttentionReader`, `IRecentItemsReader`.
- Infrastructure: `SampleOrganizationContext` (Northgate Health), `SampleAttentionReader`, `SampleRecentItemsReader` with the sample of the feature brief, times computed relative to the moment of the request:
  - attention: Needs review (now − 2 h), Changes requested (now − 5 h), Run failed (now − 6 h), Broken reference (now − 26 h); targets `analyses`, `reports`, `analyses`, `reports`.
  - recent: Tests Pending at Discharge, detail "edited by you", now − 3 h, `published`; Q3 2026 Executive Briefing, detail "2 changes proposed by the assistant", now − 4 h, `in-review`, `byAssistant` true; Physician Benchmarking, detail "Daniel Reyes", now − 26 h, `draft`; run_01JA7Q…, detail "Tests Pending at Discharge", today 06:00 (yesterday 06:00 when the request comes earlier), no lifecycle, type "Run". Targets `analyses`, `reports`, `analyses`, `analyses`.
- Every sample reader opens with a short comment: which feature replaces it (attention: Analysis, Report, Sources, Tasks producers, `home-later-kinds`; recent: the owning modules' activity) and what it must keep (shape, order by urgency or recency, scoping by Organization).
- Api: `GET /home/attention` → `{ items: AttentionItem[] }`, `GET /home/recent` → `{ items: RecentItem[] }`, fields exactly as in the feature brief's contract; camelCase; enums serialized as their lowercase kebab strings; `lifecycle` null when absent.
- Each request logs the query name, the Organization id and the item count.
- Tests: each handler returns what its reader gives for the Organization; each endpoint answers 200 with the expected shape and enum strings.

## Acceptance

1. `GET /home/attention` answers 200 with four items in the order Needs review, Changes requested, Run failed, Broken reference; tones `warn`, `accent`, `danger`, `danger`; action labels Review, Open comment, Open run, Fix; each has `id`, `kindLabel`, `tone`, `title`, `context`, `at`, `actionLabel`, `target.entry`, `target.id`.
2. `GET /home/recent` answers 200 with four items; lifecycles `published`, `in-review`, `draft`, null; only the second has `byAssistant` true; the fourth has `typeLabel` "Run".
3. Every `at` is an ISO 8601 date-time.
4. `pnpm --filter @titration/titration check` and `test` exit 0.

## Constraints

- Handler names follow the catalog (`ListAttention`, `ListRecentItems`); handlers never call each other; Application never references Infrastructure.
- No colours, hex, CSS class names or component names in any answer (ADR 0014).
- Copy in English, vocabulary rule 9 (never "feed" in new text, never "import").
- No role parameter in phase 1 (out of scope, `home-role-routing`).

## Out of scope

- Upcoming and sources (ticket 02). OpenAPI document (ticket 03). Any state the sample does not produce. Persistence.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
