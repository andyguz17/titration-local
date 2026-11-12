# Ticket 02 · Publish Analysis canvas v28 and delete the proposal canvas

Feature: `analysis-delete` · Epic: `01-design` · Size: S · Depends on: `01-design/01-brief-and-artboards`

This ticket is run by the orchestrator itself, not by an implementer: only the session has the Artifact tool.

## Read first

- `.agents/skills/refine-canvas/SKILL.md` (steps 5.2 and 6), `.agents/skills/mockup-artboards/SKILL.md` (step 4)
- `docs/design/03-artifacts.md`, the "Titration Analysis" row (canvas URL `https://claude.ai/artifact/HPqdZsw4memrem9SJnHWx6`)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-delete/brief.md`, "Design gaps recorded" (Andy's confirmation of the exact changes, 2026-11-10)

## Requirement

1. Regenerate the Analysis artboards from the worktree's generator into a scratch root and publish the **full** set (39 artboards, `canvas.json`, the design-system files) to the existing Analysis canvas URL. The canvas shows v28; `canvas.json` keeps `pages: []`.
2. Delete the proposal canvas `https://claude.ai/artifact/Ep7A5T5EeDURxxfFyJ5Wno`. It is not registered or linked anywhere.
3. If the generator's output had to change to publish, copy it back to `docs/design/mockups/analysis/` so repo and canvas agree.

## Acceptance

1. The publish result of the Analysis canvas lists the five `Library-Delete-*` artboards among its files.
2. The proposal canvas no longer exists.
3. No file of the repo names the proposal canvas URL.

## Constraints

- The canvas is a rendering; the repo is the source. Never edit the canvas by hand.
- No screenshots, no Playwright (review happens in the canvas).

## Out of scope

- Any change to the brief or the generator (ticket 01).

## Definition of done

- The orchestrator records the publish result (version id) in its report.
- Nothing to commit unless requirement 3 applied.
