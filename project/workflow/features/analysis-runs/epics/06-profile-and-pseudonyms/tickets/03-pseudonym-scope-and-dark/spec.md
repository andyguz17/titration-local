# Ticket 03 · The pseudonym scope and dark

Feature: `analysis-runs` · Epic: `06-profile-and-pseudonyms` · Size: S · Depends on: `06-profile-and-pseudonyms/02-break-down-by-this`

## Read first

- `docs/modules/02-analysis/analysis-runs/brief.md` (S8; Contracts and data: the pseudonym scope as typed configuration with the default "pseudonyms")
- `docs/design/modules/02-analysis/brief.md`, "States" (Permission-limited: provider names follow the viewer's scope, pseudonyms by default)
- `docs/reference/14-security-privacy-multi-tenancy-and-audit.md` (the `provider-identified` scope)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, the givens on pseudonyms; `docs/design/05-pending.md` rows 56, 57, 97
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`, `.agents/skills/ui/SKILL.md`
- `services/titration/Titration.Infrastructure/Database/ProductDatabaseOptions.cs` (typed options with validation), `Titration.Application/Analyses/Runs/` (`GetRun`, `ListRuns`, `DownloadOutput`)
- `apps/web/src/pages/analyses/*.test.tsx` (the dark theme tests the workbook added: `test(web): cover analysis pages in the dark theme`), `apps/web/src/theme.css`

## Requirement

- Typed options `Analyses` with `ProviderNames`: `pseudonyms` (default) | `identified`, validated at start-up (any other value fails the start with a plain message); one structured log line at start-up naming the scope. `GetRun`, `ListRuns` items and `GetAnalysis` block results carry `providerNames` with the configured value; the CSV download adds no header. Nothing transforms data: the loaded data carries pseudonyms only, so both values show the same rows today, and the README says so in one sentence (the identified path is exercisable only when identified data exists; Admin will own the setting).
- Dark theme: page tests in the dark theme for the Runs list and detail, the error row and detail, the profile, the running and stale rows, following the pattern the workbook used; any contrast gap found against pending row 57 is fixed in `packages/ui` tokens with a fidelity test, not in the app.
- `services/titration/README.md`: the option in the configuration paragraph.

## Acceptance

1. Given no configuration, when the service starts, then the log has a line naming `pseudonyms` and `GET /analyses/tests-pending-at-discharge/runs/<id>` carries `"providerNames":"pseudonyms"`.
2. Given `Analyses__ProviderNames=identified`, then the field reads `identified` and the rows are the same.
3. Given `Analyses__ProviderNames=real`, then the service fails to start with a message naming the allowed values.
4. Given the `by_provider` output of a run, then every provider value starts with `PR-` in the page, in the CSV and in the API.
5. Given the dark theme tests, then they pass for the five screens above.

## Constraints

- No transformation of data; no role check (pending row 97).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Admin setting; roles; identified data.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check`, `test`, `pnpm --filter @titration/web check`, `test` are green; the ui skill greps find nothing.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
