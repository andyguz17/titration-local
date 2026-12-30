# Ticket 01 · The marked part: a rule and a tag

Feature: `analysis-new-mark` · Epic: `01-mark-and-count` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` (tokens never hex; accent roles; fix parts in `packages/ui`; light and dark; compare with the artboard)
- `docs/modules/02-analysis/analysis-new-mark/brief.md` (Scope, Behaviour, Acceptance) and its `reference/Proposed-Kept-A.png`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-new-mark/brief.md` (decisions 1, 8, 9, 11)
- `docs/design/mockups/conversation-first/project/conversation-first.css`, rules `px-new-a` and `px-new-a__tag` (the measures)
- `packages/ui/src/page/new-mark.tsx`, `new-mark-dots.ts`, `new-bar.tsx`, `new-bar-state.ts`, `new-below.tsx`, `bridge.ts`, `page.tsx`, `packages/ui/src/page.ts`, their tests, stories and fixture
- `packages/ui/src/styles/styles.css`, the `new-mark-*`, `new-bar-*` and `new-below-*` block
- `apps/web/src/artifact-frame/frame/page-jsx.ts`, `page-view.tsx` and their tests; `apps/web/frame-test/artifact-frame.spec.ts` and `harness.tsx`
- `packages/ui/README.md` (the `MarkedBlock` and `NewComponentsBelow` rows)

## Requirement

A block that differs from the version before is drawn as a marked part: exactly as any other part, plus a rule down its left side and a tag above its first line. Everything the orb mark brought is removed from `@helios/ui` and from the frame.

## Acceptance

1. A marked part has a 2 px rule on its left in the strong accent token for its full height, and its content starts 16 px from the rule.
2. Above the part, inside the rule, a tag reads exactly "New in version N" (N is the version that is open): 11 px, weight 600, accent text token on the soft accent fill, 4 px corners, one line.
3. Differing blocks that follow one another under the same parent are one part: one unbroken rule down all of them and one tag above the first. Differing blocks apart from one another are separate parts, each with its rule and tag.
4. A block the version changed carries the same mark as one it added.
5. The part is never tinted, covered, outlined or animated, with or without reduced motion. Pointing at it or focusing it brings nothing.
6. No orb, no dots, no bar, no "Seen" and no button at the foot of the page exist in the frame; the text "more new component" appears nowhere.
7. The marked part works in light and dark.

## Constraints

- The marked part keeps `data-slot="new-mark"` on its outer element (one per part, not per block); the tag carries `data-slot="new-tag"`.
- Use the `Badge` of `@helios/ui` for the tag if its measures match acceptance 2; otherwise fix the gap in `packages/ui`, no parallel component and no custom CSS in the app.
- Remove: the orb button, `MarkDots` and `new-mark-dots.ts`, `NewBar` and its state, `NewComponentsBelow` and its export, the arrival animation, the `new-mark-*`, `new-bar-*`, `new-below-*` styles, keyframes and reduced-motion rules, the sub-block halo utilities, their stories, fixture and tests. The `orb-*` styles and `packages/ui/src/components/orb/` stay untouched.
- The bridge no longer offers a way to settle a block (`seen`) and the marked part no longer reads the sentence of the version (`what`); callers in `apps/web` are adjusted so every workspace stays green. The host side of Seen is ticket 03.
- A block that a person had settled with Seen is marked like any other.
- Vocabulary: AGENTS.md rule 9. Sentence case.
- Update `packages/ui/README.md` in place.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The count on the line under the header and the scroll to a part (ticket 02).
- Which version marks (ticket 03); the server (epic 02); boards and briefs (epic 03).
- A mark on anything smaller than a block.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that asserted what this ticket retires is changed or removed here (AGENTS.md rule 20), with no compatibility path left.
- `pnpm check`, `pnpm test` and `pnpm build` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that describes what was removed.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
