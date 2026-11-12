# Ticket 01 · Generated types

Feature: `home-page` · Epic: `03-web-connection` · Size: L · Depends on: `02-home-reads/03-openapi-document`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/home-page/brief.md` (decisions 2 and 6, "Contract")
- `docs/decisions/0014-titration-service.md`, `0013-web-app-architecture.md`, `0001-pnpm-turborepo-monorepo.md`
- `AGENTS.md` (rules 5, 13, 15)
- `.agents/skills/ui/SKILL.md`, `.agents/skills/repo-hygiene/SKILL.md`
- `apps/web/package.json`, `apps/web/README.md`, `turbo.json`, `.gitignore`
- `services/titration/README.md` (where the OpenAPI document is written)

## Requirement

`apps/web` derives its Titration types from the service's OpenAPI document, never by hand:

- A generation step with `openapi-typescript` (new devDependency of `@titration/web`) reads `services/titration/openapi/titration.json` and writes the types into `apps/web/src/services/titration/` (a generated file, git-ignored).
- It runs before the web's `dev`, `check`, `test` and `build`, so no command sees stale or missing types.
- Turborepo builds `@titration/titration` before the web's `dev`, `check`, `test` and `build` (for example a `workspace:*` devDependency on `@titration/titration`, so `^build` orders them).
- `apps/web/src/services/titration/` also exports named aliases for the schemas the web uses (`AttentionItem`, `RecentItem`, `UpcomingItem`, `SourcesSummary`, `Target`, `Tone`, `Lifecycle`).
- A test proves that `Tone` is exactly the five values (a type-level check that fails to compile when the document changes).
- `apps/web/README.md`: one short paragraph on where the types come from and that they are regenerated automatically.

## Acceptance

1. From a checkout with no generated files, root `pnpm build` and `pnpm check` exit 0.
2. After those commands `git status --porcelain` prints nothing.
3. `pnpm --filter @titration/web test` exits 0.
4. Renaming a field in the service's document (simulated by the implementer in a test or by hand, then reverted) makes `pnpm --filter @titration/web check` fail; state how it was checked in the report.

## Constraints

- Nothing generated is committed (rule 5).
- Respect the layers of ADR 0013: types live under `src/services/`; `shell/boundary.test.ts` stays green.
- No other new dependency.

- Council verdict 2026-10-20 (`.claude/workflow/features/home-page/council/2026-10-20-openapi-type-generator.md`), overrides "no other new dependency" for these items only:
  - Pin `openapi-typescript` exactly `7.13.0` in `apps/web`. Add a root `.pnpmfile.cjs` whose `readPackage` hook, only for `openapi-typescript@7.13.0`, removes the `typescript` peer and adds a regular dependency `typescript: ~6.0.2`; it throws a clear error if `openapi-typescript` resolves to any other version. List `.pnpmfile.cjs` in the README root allowlist (AGENTS.md rule 7) and name the hook, its reason (TS 7 has no compiler JS API) and its exit (drop it when openapi-typescript supports TS 7) in ADR 0014's contract section.
  - Turbo 2.11.9 ignores the `turbo` key in package.json. Create `services/titration/turbo.json` with `extends: ["//"]`, `cache: false` on every task, and `dependsOn: ["build"]` on `check`, `test` and `dev`; delete the `turbo` key from `services/titration/package.json`. In root `turbo.json`, `dev` gets `dependsOn: ["^build"]`. Do not touch `services/mcp`.
  - Prove generation runs once on TS 6.0.3 with a cold turbo cache (`--force`).


## Out of scope

- HTTP calls, proxy, store, pages (tickets 02 and 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- Root `pnpm check`, `pnpm test`, `pnpm build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
