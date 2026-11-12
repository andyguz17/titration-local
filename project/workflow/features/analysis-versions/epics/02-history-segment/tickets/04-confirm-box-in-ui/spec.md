# Ticket 04 · The in-place confirmation box in @helios/ui

Feature: `analysis-versions` · Epic: `02-history-segment` · Size: S · Depends on: none

## Read first

- `docs/modules/02-analysis/analysis-versions/brief.md` ("Components from `@helios/ui`": the gap to confirm)
- `AGENTS.md` (rules 1, 2, 3, 10, 13)
- `.agents/skills/ui/SKILL.md` ("a confirmation is a box in place", component map, Storybook and checks)
- `docs/design/05-pending.md` row 16 (the boxes are not drawn; this is the component the ui skill fixes)
- `packages/ui/src/index.ts`, `packages/ui/src/components/alert/alert.tsx`, `list-detail/list-detail.tsx` (`ListDetailBand`), `dialog/alert-dialog.tsx` (what not to copy), the Storybook stories of a comparable component

## Requirement

Export `ConfirmBox` from `@helios/ui`: a confirmation rendered in place, inside the page flow, never a modal or popover.

- Props: `title` (one question, for example "Restore version 0.1?"), `children` (the consequence in one or two sentences), `confirmLabel`, `cancelLabel` (default "Cancel"), `onConfirm`, `onCancel`, `tone` (`"default"` | `"danger"`), `busy` (the confirm button busy, both buttons blocked), `error` (text shown under the body in the error style).
- Visual: a raised surface with the card radius and the surface shadow, the title in the section style, the body in body text, the buttons right-aligned, confirm primary (danger pair when `tone` is `danger`). Opens with focus on the cancel button; Escape calls `onCancel`; `role="group"` with `aria-labelledby` the title. Honors reduced motion. Light and dark.
- A Storybook story with both tones, the busy and the error states.
- Documented in the ui skill's component map (one line) so the next analysis knows it exists.

## Acceptance

1. `import { ConfirmBox } from "@helios/ui"` renders the title, body, Cancel and the confirm label; pressing them calls `onCancel` and `onConfirm`.
2. With `tone="danger"` the confirm button uses the danger pair; with `busy` both buttons are disabled and the confirm shows the busy state; with `error` the text appears under the body.
3. Escape calls `onCancel`; on mount focus is on Cancel.
4. The story renders in Storybook in light and dark.

## Constraints

- No `Dialog`, no portal, no overlay; the box is part of the page flow.
- Tokens only, no hex; the existing component conventions of `packages/ui` (file layout, exports, story).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Replacing `DeleteBlockDialog` (pending row 96).
- Any use of the box (tickets 05 and epic 04).

## Definition of done

- Tests for the props, the tones, busy, error, Escape and focus pass; the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green; `pnpm --filter @helios/ui build` succeeds.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
