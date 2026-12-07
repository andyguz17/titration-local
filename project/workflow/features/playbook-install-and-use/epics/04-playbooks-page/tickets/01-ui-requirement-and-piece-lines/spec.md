# Ticket 01 · Requirement line and piece line in `@helios/ui`

Feature: `playbook-install-and-use` · Epic: `04-playbooks-page` · Size: S · Depends on: none

## Read first

- `docs/modules/12-playbooks/playbook-install-and-use/brief.md` (section "Components from `@helios/ui`": the two gaps)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-install-and-use/brief.md` (decision 11, "Copy")
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/README.md`, sections "List and detail" and "Work on it" (the Rules paragraph)
- Artboards in `docs/design/mockups/conversation-first/project/`: `Playbooks.dc.html` (P1: `.cv-req`, `.cv-req--ok`, `.cv-req--miss`, `.cv-line--piece`, `.cv-piece__ic`), `Playbooks-Installed.dc.html` (P2), `Playbooks-Install-Failed.dc.html` (P13: the danger line), `Playbooks-Unchecked.dc.html` (P14: the warning line with its action and a requirement not checked)
- `packages/ui/src/components/source-line/` (a flat line component with its stories and test: the folder shape to imitate), `packages/ui/src/components/badge/badge.stories.tsx` (story conventions), `packages/ui/src/components/list-detail/list-detail.tsx` (the detail column these lines sit in), `packages/ui/src/index.ts` (exports)

## Requirement

Two components exist in `@helios/ui` and are exported from its main entry point.

**`RequirementLine`** (folder `packages/ui/src/components/requirement-line/`, files `requirement-line.tsx`, `requirement-line.stories.tsx`, `requirement-line.test.tsx`). One flat line: a mark at the left, a label, a note, and an optional action at the right end. Its `state` is one of:

- `available`, `missing`, `unchecked`: a requirement of a playbook, drawn as P1 draws `.cv-req--ok` and `.cv-req--miss`, and as P14 draws a requirement that was not checked.
- `danger`, `warning`: a notice of the page, in the same line shape, drawn as P13 (danger) and P14 (warning) draw them.

The parts are `RequirementLine`, `RequirementLineLabel`, `RequirementLineNote` and `RequirementLineAction`. The action is only drawn when given; it is a link-styled button at the right end of the line.

**`PieceLine`** (folder `packages/ui/src/components/piece-line/`, files `piece-line.tsx`, `piece-line.stories.tsx`, `piece-line.test.tsx`). One flat line of "What is inside": the icon of its kind, the name, and one line of text under or beside it as P1 draws `.cv-line--piece`. Its `kind` is `analysis` or `guide`. The parts are `PieceLine`, `PieceLineName` and `PieceLineText`.

Both are separated from their siblings by a hairline, as P1 draws consecutive lines.

## Acceptance

1. `import { RequirementLine, RequirementLineLabel, RequirementLineNote, RequirementLineAction, PieceLine, PieceLineName, PieceLineText } from "@helios/ui"` resolves.
2. A `RequirementLine` renders its label and its note as text and carries its state in `data-state` (`available`, `missing`, `unchecked`, `danger`, `warning`).
3. The state is never told by colour alone: each state draws a different mark.
4. A `RequirementLine` with state `danger` has `role="alert"`; with state `warning` it has `role="status"`; the three requirement states have no live-region role.
5. A `RequirementLineAction` renders a button with its text, calls its `onClick` when pressed, and is not rendered when the line has none.
6. A `PieceLine` renders its name and its text, draws a different icon for `analysis` and for `guide`, and the icon is hidden from assistive technology.
7. Storybook has `Patterns/RequirementLine` with one story per state (five) plus one of a warning with an action, and `Patterns/PieceLine` with one story per kind (two).
8. `packages/ui/README.md` names both components in its "List and detail" section, one or two sentences each.

## Constraints

- Flat lines with hairlines. Never a box, a border around the line, a filled ground or a rounded container: the owner rejected boxed banners for these notices (decision 11). `NoticeBar`, `Alert` and `Card` are not used and not changed.
- Colours, sizes and spacing come only from the tokens of the library; no literal colour, no dark-mode override in the component.
- Geometry follows the artboards named above. If P13 or P14 is not in the folder, draw the danger and warning lines with the geometry of `.cv-req` of P1, the danger and warning status tokens for the mark and the label, and tag those stories `inferred`.
- The components carry no copy of their own: every text comes from the caller.
- `PieceLine` has no `report` kind: report pieces of a playbook are not part of this feature. (analyst)
- No `*.fixture.tsx` and no fidelity entry: a fixture rebuilds a preview of `docs/design/mockups/design-system/components/`, and none exists for these two. (analyst)
- One component with five states instead of a separate notice component, because the ticket asks for the same line shape. (analyst)
- Icons come from `@helios/ui/icons`; an icon that is missing is added with the package's `icons` script, never drawn inline.
- Vocabulary of AGENTS.md rule 9 in stories and tests: Assistant, Conversation, Organization; never "chat", "tenant", "mapping", "import", "sync".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Using the components in `apps/web` (ticket 02 and 03).
- Any change to `ListDetail`, `Badge`, `NoticeBar` or `SourceLine`.
- A design-system folder under `docs/design/mockups/design-system/components/`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- `packages/ui/README.md` updated as acceptance 8 says.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
