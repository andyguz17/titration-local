# Ticket 02 · The Shell design records the version under the brand

Feature: `health-version-and-fixes` · Epic: `04-brand-version` · Size: S · Depends on: `04-brand-version/01-brand-version-line`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 16)
- `.agents/skills/mockup-artboards/SKILL.md` (generation and check; never edit a `.dc.html` by hand)
- `docs/design/modules/00-shell/brief.md`: point 1 ("The version moved from the brand to the user menu"), point 9 (user menu ends with "Titration v0.1.0 · Helios FHIR Server"), the Decision log (last row v17, 2026-11-05)
- `docs/design/05-pending.md` row 59 (the Home and Admin artboards draw "the version under the brand"; the decided layout "version in the user menu"), and the file's rules for editing a row
- `docs/design/mockups/shell/build_shell.py` and `canvas.json` (the sidebar brand and the user menu footer), `docs/design/mockups/artboard-contract.md` line 68 ("Brand: orb 28px + Titration + v0.1.0")
- `docs/modules/00-shell/shell-frame/brief.md` S6 (user menu: "the version as the last line") and `docs/modules/00-shell/viewer-shell/brief.md` if it repeats it

## Requirement

The Shell design says what this feature built: the brand is the orb, "Titration", a quiet second line with the version (`v0.1.8`; `dev` outside a release) like HFS's "hfs v0.2.8", and the organization under it; the user menu ends with "Helios FHIR Server". Point 1 and point 9 of the Shell brief read accordingly; the Decision log gains a `2026-11-09 | v18` row naming issue #126 and the reason (follow HFS; one place for the version). Row 59 of the pending file is updated: the version under the brand is now the decided layout (the row stays open only for the organization selector box of the old Home and Admin artboards, if that part is still true; otherwise close it following the file's convention). The shell-frame feature brief's S6 line is updated to match. The artboard generator draws the version line under the brand (`v0.1.0` is fine as sample copy, or the current release) and removes the version from the user menu footer; every Shell artboard is regenerated; the artboard contract line 68 is aligned.

## Acceptance

1. Given the Shell brief, when points 1 and 9 are read, then the version is the brand's second line and the user menu ends with "Helios FHIR Server"; the Decision log has a `2026-11-09 | v18` row with `#126`.
2. Given `docs/design/05-pending.md`, when row 59 is read, then it no longer says the decided layout puts the version in the user menu.
3. Given the regenerated `Main.dc.html` (and every artboard with the sidebar), when the brand is read, then it has a version line under "Titration"; given `Menus.dc.html`, the user menu footer reads "Helios FHIR Server" without a version.
4. Running the generator again produces no diff.

## Constraints

- Edit generators and documents only; never a generated `.dc.html` by hand.
- Keep each document's row and version format.
- Nothing else in the artboards changes.

## Out of scope

- Code in `apps/web` or `packages/ui`.
- Home and Admin artboards (row 59's remaining scope).
- ROADMAP.md (orchestrator, see the brief's notes).

## Definition of done

- The artboards regenerate with no diff on a second run; the repo's artboard check passes for `docs/design/mockups/shell`.
- Nothing committed; the report lists the files touched.
