# Epic 04 · The version under the brand

Feature: `health-version-and-fixes` · Status: see `state.json`

## Goal

Under "Titration" in the sidebar a quiet second line says which version runs, the way HFS shows "hfs v0.2.8" under its name: "dev" on a developer's machine, "v0.1.8" on the hosted sandbox. The organization name stays below. The user menu stops repeating the version and ends with "Helios FHIR Server" (issue #126, first half). The Shell brief, the pending row 59 and the Shell artboards record the decision.

## Why this is one testable unit

A person opens the web and reads the sidebar and the user menu. A release build is checked by building the web with a version and reading the bundle.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py health-version-and-fixes up
```

Open: http://localhost:5274. Ready when: the sidebar shows "Titration" and "Northgate Health".

## Scenarios

### S1 · The sidebar names the version

- Given: the web at http://localhost:5274 (no release tag)
- When: the person reads the brand at the top of the sidebar
- Then: three lines: "Titration", a quiet "dev", then "Northgate Health"; the brand link's accessible name includes "dev"

### S2 · The user menu no longer repeats it

- Given: the same page
- When: the person opens the avatar menu at the top right
- Then: its last line reads "Helios FHIR Server" and contains no "v0." and no "dev"

### S3 · A release build says the tag

- Given: the web built with `VITE_APP_VERSION=0.1.8`
- When: the person searches the built bundle
- Then: it contains `v0.1.8`, and a browser opening the build shows "v0.1.8" under "Titration"

### S4 · The design says so

- Given: `docs/design/modules/00-shell/brief.md` and the regenerated Shell artboards
- When: the person reads points 1 and 9 and the Decision log, and opens `docs/design/mockups/shell/Main.dc.html` and `Menus.dc.html`
- Then: point 1 says the version is the second line of the brand (like HFS), point 9 ends the user menu with "Helios FHIR Server", the Decision log has a 2026-11-09 row, the Main artboard draws the version line under the brand and the Menus artboard's user menu footer has no version

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-brand-version-line` | M | none | `BrandVersion` in `packages/ui`; the sidebar shows `dev` or `v<tag>`; the user menu footer is "Helios FHIR Server"; `__APP_VERSION__` defaults to `dev`; web `package.json` to `0.0.0` |
| `02-shell-brief-and-artboard` | S | 01 | Shell brief points 1 and 9 and Decision log, pending row 59, `build_shell.py` and regenerated artboards |
