# Ticket 03 · Session configuration

Feature: `shell-frame` · Epic: `02-navigation` · Size: S · Depends on: `02-navigation/01-route-table`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` (Out: "the organization name and the user come from one app configuration file"; Contracts: `session` store)
- `/home/andres/Helios/titration/.claude/workflow/features/shell-frame/brief.md` (decision 4 and the given values)
- `docs/design/mockups/shell/Main.dc.html` ("Northgate Health", avatar "MO", aria-label "Maya Okafor") and `Menus.dc.html` (name, email, "Your access" lines, version line)
- `AGENTS.md` (rules 9, 11, 12)
- `apps/web/src/stores/theme.ts` (store shape), `apps/web/src/app.config.ts` if ticket 02 created it

## Requirement

One app configuration file `apps/web/src/app.config.ts` holds, as typed constants, everything the Shell shows about the organization and the person until Admin brings authentication: `organizationName` "Northgate Health"; `user` with `name` "Maya Okafor", `email` "maya.okafor@northgate.example", `initials` "MO"; `access` as three labelled lines, Roles "Analyst, Clinical reviewer", Provider names "Hidden", Assistant works on "De-identified sample"; `productName` "Titration"; `serverName` "Helios FHIR Server". The version is the app's `package.json` version, injected at build time by Vite (`define`) into a typed constant; set `apps/web/package.json` `version` to `0.1.0`. A zustand store `session` under `apps/web/src/stores/session.ts` exposes `organization`, `user`, `access`, `version` and a derived `firstName` and `versionLine` ("Titration v0.1.0 · Helios FHIR Server"); it is not persisted. Home's greeting reads `firstName` from the store.

## Acceptance

1. Given the store, when it is read in a test, then `organization.name` is "Northgate Health", `user.initials` is "MO", `firstName` is "Maya", `versionLine` is "Titration v0.1.0 · Helios FHIR Server" and `access` has three lines with the labels and values above (unit test).
2. Given the dev server, when Home opens, then the greeting still reads "Good <band>, Maya".
3. Given `apps/web/package.json`, when it is read, then `version` is `0.1.0`.
4. Given `apps/web/src`, when searched, then "Northgate Health" and "maya.okafor" appear only in `app.config.ts` and tests.

## Constraints

- Vocabulary: Organization, never tenant (rule 9). Field names in English.
- Stores never import React; the configuration file imports nothing.
- No protected health information: the sample person is the design's fictional user, nothing else.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any sign-in, roles, or organization switching; rendering the values in the sidebar or the menu (tickets 04 and epic 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check`, `test` and `build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
