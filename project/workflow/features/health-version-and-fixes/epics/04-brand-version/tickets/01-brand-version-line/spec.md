# Ticket 01 · The version as the brand's second line

Feature: `health-version-and-fixes` · Epic: `04-brand-version` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 15)
- `.agents/skills/ui/SKILL.md` (component gaps are fixed in `packages/ui`, tokens, no magic sizes; Storybook stories)
- `docs/design/01-design-system.md` §4.1 (sidebar brand) and `docs/design/modules/00-shell/brief.md` points 1 and 9 (to be updated by ticket 02: the version becomes the brand's second line, the user menu ends with "Helios FHIR Server")
- `packages/ui/src/components/sidebar/brand.tsx` (`BrandName`, `BrandOrganization`: the quiet 12px line to mirror) and its story/tests
- `apps/web/src/shell/AppSidebar.tsx` (the brand with `aria-label`), `apps/web/src/shell/UserMenu.tsx` (`DropdownMenuFooter` with `versionLine`), `apps/web/src/stores/session.ts` (`version`, `versionLine`) and `session.test.ts`, `apps/web/src/app.config.ts` (`appVersion`, `productName`, `serverName`)
- `apps/web/vite.config.ts` (`define: __APP_VERSION__ … || pkg.version`), `apps/web/vitest.config.ts`, `apps/web/src/env.d.ts`, `apps/web/package.json` (`"version": "0.1.0"`), `apps/web/Dockerfile` (`VITE_APP_VERSION=${VERSION}`), `RELEASING.md` ("No file carries the version"), `docs/decisions/0013-web-app-architecture.md` line 37
- The reference: HFS's sidebar brand is logo, product name, and under it `hfs v0.2.8` as a quiet line

## Requirement

The sidebar brand shows three lines: "Titration", the version as a quiet line in the same style as the organization line, and the organization. The version text is `dev` when the build has no version, and `v` + the version otherwise (`v0.1.8`). The library gains `BrandVersion` next to `BrandOrganization` (same tokens, exported, in the brand story), and the app composes `BrandName`, `BrandVersion`, `BrandOrganization`. The brand link's accessible name becomes "Titration dev, Northgate Health" / "Titration v0.1.8, Northgate Health". The user menu footer reads only "Helios FHIR Server". `__APP_VERSION__` is `VITE_APP_VERSION` when set and non-empty, otherwise the literal `dev`; nothing reads `package.json`, whose `version` goes to `0.0.0` like every other workspace. In the rail (collapsed sidebar) the version hides with the rest of the brand text, as the organization does.

## Acceptance

1. Given a dev build, when the sidebar renders, then under "Titration" a line reads exactly `dev` and under it the organization; the brand link's `aria-label` is `Titration dev, Northgate Health`.
2. Given `VITE_APP_VERSION=0.1.8` at build time, when the sidebar renders, then the line reads `v0.1.8` and the `aria-label` is `Titration v0.1.8, Northgate Health`.
3. Given the user menu, when opened, then its footer is `Helios FHIR Server` with no version.
4. Given `apps/web/package.json`, when read, then `"version": "0.0.0"`, and `vite.config.ts` and `vitest.config.ts` no longer read `pkg.version`.
5. `BrandVersion` is exported from `@helios/ui`, documented in the brand story, and styled like `BrandOrganization` (12px, muted, truncating).
6. Tests: `session.test.ts` asserts the new footer text and the two version texts (`dev`, `v0.1.8`); an `AppSidebar` test asserts the three lines and the `aria-label`; a brand test or story covers `BrandVersion`.

## Constraints

- No hex colours or magic sizes: reuse the `text-dense-12` and `text-muted-foreground` tokens of `BrandOrganization`.
- The version text has no "Titration" prefix (the name is the line above; HFS repeats "hfs" only because its title line is "Helios FHIR Server").
- Vocabulary of rule 9; copy exactly `dev`, `v0.1.8`, `Helios FHIR Server`.
- `app.config.ts` stays the only reader of `__APP_VERSION__` (ADR 0013).
- Do not change the Dockerfile or `release.yml`: they already pass the tag's version.

## Out of scope

- The brief, pending rows and artboards (ticket 02).
- Showing the git commit.
- Services' versions (epic 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `test`, `pnpm --filter @titration/web check` and `test` are green; `VITE_APP_VERSION=0.1.8 pnpm --filter @titration/web build` succeeds.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
