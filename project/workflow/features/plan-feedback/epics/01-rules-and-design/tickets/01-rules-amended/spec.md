# Ticket 01 · Rules amended

Feature: `plan-feedback` · Epic: `01-rules-and-design` · Size: S · Depends on: none

Done by the analyst in the planning session (text only, no code).

## Read first

- `AGENTS.md` (rules 3, 4, 10)
- `.agents/skills/ui/SKILL.md` ("Procedure for a UI change")
- `.agents/skills/refine-canvas/SKILL.md`
- `.claude/skills/analyze/SKILL.md` step 6 (local, not committed)
- `/home/andres/Helios/titration/.claude/workflow/features/plan-feedback/brief.md` (decisions 2, 3)

## Requirement

The repo's rules say how a product decision taken during delivery lands, and how canvas versions are kept.

- `AGENTS.md` rule 10: a screen or state without an artboard is undesigned; it is decided with the product owner on a proposal canvas (`refine-canvas`), folded into the original canvas and the module brief, and only then built; a pending row records only a decision that was deferred. Design changes never happen in code.
- `AGENTS.md` rule 4: a canvas shows its current version; `03-artifacts.md` records each version with what changed against the previous one; git keeps the sources of every version.
- `.agents/skills/ui/SKILL.md` procedure step 1 and step 5 say the same in the skill's words.
- `.agents/skills/refine-canvas/SKILL.md`: applies during delivery as well as in design sessions; "versions are never deleted" becomes "the canvas shows the current version; every version's sources are in git and its row in `03-artifacts.md` says what changed"; step 5.2 publishes the full set to the same URL; the `03-artifacts.md` entry format is spelled out.
- `.claude/skills/analyze/SKILL.md` step 6 (local): a design gap found in the briefing goes through `refine-canvas` with the person before the folder is written; a pending row only when the person defers it.

## Acceptance

1. Given `AGENTS.md`, when rule 10 is read, then it names the proposal canvas, the original canvas, the brief and "only then built", and limits pending rows to deferred decisions.
2. Given rule 4, then it says a canvas shows its current version and `03-artifacts.md` records what changed per version.
3. Given the `ui` and `refine-canvas` skills, then no sentence tells an implementer to add a pending row for an undesigned state as the first step, and no sentence says canvases keep one page per version.

## Constraints

- English; rule numbers unchanged; one sentence per fact (rule 3).
- Nothing else in `AGENTS.md` changes.

## Out of scope

- Writing an ADR: process rules live in `AGENTS.md`, not in `docs/decisions/`.

## Definition of done

- The four files edited in the worktree, committed on `feat/plan-feedback` as `docs(agents): record delivery design decisions through refine-canvas`.
