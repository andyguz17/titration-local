# Ticket 01 · Testing matrix T4 and the ROADMAP lines

Feature: `analysis-delete` · Epic: `05-docs` · Size: S · Depends on: `04-assistant/02-assistant-instructions`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-delete/brief.md` (Understanding, Scope, Decisions)
- `AGENTS.md` (rules 3, 9, 13)
- `docs/testing/MANUAL_TESTING_MATRIX.md`: the summary row of T4 and steps 4.8 and 4.13 (read the steps around them for the format)
- `ROADMAP.md`: the rules at the end ("How this file is kept"), "Shipped" › Analysis, "Next" › "0 · Decided fixes to what is shipped" and the part of Next that depends on Admin and roles, the "Last updated" line
- `docs/modules/02-analysis/README.md` (the feature index of the module)

## Requirement

1. `docs/testing/MANUAL_TESTING_MATRIX.md`:
   - The T4 summary row no longer says "(delete: TODO)".
   - Step 4.8, no `TODO`: in the library, open the ⋯ menu of a draft, choose Delete, confirm in the box under the row. Expected: the box is titled `Delete “<name>”?`, says what is deleted and "This cannot be undone."; after confirming, the analysis is gone from the library and from search, and its address shows "This analysis does not exist." Also in the step or a step next to it: a published analysis shows Delete disabled with "Deprecate it first."
   - Step 4.13, no `TODO`: ask "Delete this analysis." on a draft. Expected: one plan that names the analysis and what goes with it, one confirmation, then it is gone and the page shows the library; on a published analysis the Assistant proposes one plan with two steps, Deprecate then Delete.
   - Nothing in the matrix promises what is not built: no sentence that reports and hooks "say so" (that waits for Reports and Measured by; pending rows 183 and 184).
2. `ROADMAP.md`:
   - The line "Delete an analysis from the library, by hand and through the Assistant (testing matrix, T4)" leaves Next and goes to Shipped › Analysis in that section's format, dated 2026-11-10 and linked to issue #167. The pull request link is added by the orchestrator when the pull request is open.
   - A new line in Next, in the part that depends on Admin and roles: "Only the owner or an administrator deletes a draft analysis, once there is identity ([#169](https://github.com/HeliosSoftware/titration/issues/169))".
   - The "Last updated" line follows the file's rule.
3. `docs/modules/02-analysis/README.md`: if the index lists what the built features cover, one line that deleting an analysis shipped with issue #167 (no new feature brief: the Decision log of the design brief is the source).

## Acceptance

1. The matrix has no `TODO` in the T4 summary row, in 4.8 or in 4.13, and both steps carry the expectations above.
2. "Delete an analysis" appears once in the ROADMAP's Shipped part and not in Next; the #169 line is in Next.
3. No sentence in the three files contradicts the brief's decisions.

## Constraints

- Plain words, one line per ROADMAP feature; vocabulary of AGENTS.md rule 9.
- Do not renumber matrix steps.
- Follow the existing format of each file.

## Out of scope

- Any other matrix scenario or ROADMAP line.
- READMEs of the services (done by the tickets that changed them).

## Definition of done

- The three files read true against the feature brief.
- Nothing committed; the report lists the files touched.
