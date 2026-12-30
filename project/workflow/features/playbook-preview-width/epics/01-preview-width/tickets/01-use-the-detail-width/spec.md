# Ticket 01 · The preview uses the width of the detail

Feature: `playbook-preview-width` · Epic: `01-preview-width` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `.agents/skills/mockup-artboards/SKILL.md`, "Generators and what they load"
- `docs/modules/12-playbooks/playbook-preview/brief.md`, "Acceptance" and "Design gaps"
- `docs/design/modules/12-playbooks/brief.md`, "Decision log"
- `apps/web/src/pages/playbooks/PlaybookPreview.tsx`: the maximum is in `PLACE` (opening and could not be read) and in the classes given to `FolderTabs` (drawn)

## Requirement

The view Preview of a playbook takes all the width the detail gives it, in every state. No other maximum replaces the 700 px: the analysis page already has its own, 880 px and centred, wherever it is drawn.

The documents and the board say the same:

- The acceptance line "The panel is at most 700 px wide, with a hairline border, 4 px corners and no shadow" of the feature brief says instead that the panel takes the width of the detail, in every state, with the same border, corners and no shadow.
- One row is added to the Decision log of the Playbooks module brief, dated 2026-12-22, in the format of its latest rows: the preview takes the width of the detail (#771); the maximum of 700 px came from the board's styles and never showed there, because the detail drawn on P2 is narrower than it; the analysis keeps its own maximum of 880 px.
- `max-width:700px` leaves the two rules `.cv-ld__detail .px-tabs` and `.px-sample` in `docs/design/mockups/conversation-first/gen/after_demo/after_demo.css`. `project/` is then regenerated from the repo root with `python3 -I docs/design/mockups/conversation-first/gen/patch_base.py` and `python3 -I docs/design/mockups/conversation-first/gen/build_all.py`. On an unchanged tree the two produce no difference, so the only difference expected in `project/` is those two rules in `conversation-first.css`.

## Acceptance

1. Given a window 1420 or 1920 px wide, when the preview is drawn, then the right edge of its panel is the right edge of the detail's content.
2. Given the preview is opening or could not be read, then its area has the same left and right edges as when it is drawn.
3. The note "Example data" ends at the right edge of the panel. For a playbook that can be installed, the foot spans the panel, with Install at its right end.
4. The text sections of About keep their reading width.
5. The feature brief, the Decision log and the styles of the board no longer give 700 px as the width of the preview; the log row names it only as the past value.

## Constraints

- Keep the minimum height of 360 px and the way the preview fills the height.
- The change is in the classes `apps/web` gives; `FolderTabs` and the rest of `packages/ui` do not change.
- English, with the vocabulary of AGENTS.md rule 9.

## Out of scope

- The widths of About, of the install strip and of the analysis page.
- Any test of widths or classes.
- Publishing the canvas: P2 looks the same.
- `ROADMAP.md`: this is a bug, not a feature.

## Definition of done

- The existing tests still pass; no new test is needed.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first` reports nothing that it does not report on `origin/main`.
- No generated leftovers such as `__pycache__` are listed as changes.
- Nothing committed; the report lists the files touched.
