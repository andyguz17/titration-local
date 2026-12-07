# Ticket 03 · Decisions and release documents say what the deploy does now

Feature: `loads-through-hie` · Epic: `03-deploy-seed` · Size: S · Depends on: `03-deploy-seed/02-views-leave-the-seed`

## Read first

- `AGENTS.md` (rules 3, 4, 13)
- `/home/andres/Helios/titration/.claude/workflow/features/loads-through-hie/brief.md`
- `docs/decisions/0025-release-deploys-to-titration-heliossoftware.md` (amendments 2026-10-30, 2026-11-12), `0032-generic-views-no-single-analysis.md`, `0037-views-made-by-the-assistant.md` (points 6 and 8), `0027-ingestion-in-hie-files-only.md`, `docs/decisions/README.md` (dated lines near 100-104 and 128)
- `RELEASING.md` (line near 83: deploy order; line near 97: the seed log lines a release check expects)
- `infra/compose/README.md` ("Load HFS", lines 59-75)
- `.agents/skills/release/SKILL.md` (lines 17-18)
- `docs/testing/TPAD_V5_CHARTS_AND_PROMPTS.md`, `TPAD_V6_CHARTS_AND_PROMPTS.md` ("What main loads"; their SQL reads the 34 views)
- `docs/design/05-pending.md` rows 152 and 153

## Requirement

The documents that describe the direct load and the seeded views are brought to what the feature built, with dated amendments (2026-11-25) rather than rewrites of history: ADR 0025 (the seed creates an HIE source, the deploy starts HIE first, the new log lines, no views), ADR 0032 and ADR 0037 point 8 (no stack loads the generic views; they are test material), ADR 0037 point 6 (a kept shape or profile also goes stale when the engine receives data; the conformance types are not the Organization's data), ADR 0027 (the development sample and the deploy dataset both arrive through HIE), the dated lines of `docs/decisions/README.md`, `RELEASING.md`, `infra/compose/README.md`, the release skill, pending rows 152 and 153 (closed by this feature), and a dated note at the top of the two TPAD testing pages that their queries were written over the 34 views no stack loads any more.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `RELEASING.md` lists the seed log lines the seed now prints (`resource counts match the manifest: 24 of 24`, `seed: done · 3475 patients`) and none about views.
2. ADR 0025, 0027, 0032 and 0037 each carry an amendment dated 2026-11-25 that names issue #439; no earlier text is deleted.
3. `infra/compose/README.md` "Load HFS" describes the HIE source, the variables as ticket 01 left them, and that no views are loaded; the measured timing it quotes is replaced by the one the orchestrator hands over, or marked as measured on the direct load.
4. Rows 152 and 153 of `docs/design/05-pending.md` are marked resolved with the date, in that file's format.
5. Both TPAD testing pages open with the dated note.

## Constraints

- Facts only; one place per fact (rule 3): link, do not copy.
- The orchestrator passes the measured seed duration and Assistant timing in the prompt; if it passes none, write no number.
- English; vocabulary of rule 9 (a source receives).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Rewriting the TPAD pages' SQL.
- Any code.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `git diff --stat` shows only `.md` files` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
