# Ticket 01 · The strip of pieces

Feature: `playbook-studio` · Epic: `03-pieces` · Size: M · Depends on: none

## Read first

- `docs/modules/12-playbooks/playbook-studio/brief.md` and `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/brief.md` (decisions 5 and 6, Givens)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/ui/SKILL.md` (the component table; how a part is added to the library)
- `docs/design/modules/12-playbooks/brief.md` ("Patterns fixed here": the studio is a mode of the same surface)
- Artboards in `docs/design/mockups/conversation-first/project/`: `Studio.dc.html`, `Studio-Report.dc.html`, `Studio-Guide.dc.html` (the strip in its three selections), and, until epic 01 folds them in, `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/proposal/project/Studio-Empty.dc.html` and `Piece-Broken.dc.html`
- `packages/ui/README.md`, `packages/ui/src/index.ts`
- Parts to imitate in structure, story and test: `packages/ui/src/components/piece-line/` (`piece-line.tsx`, `.stories.tsx`, `.test.tsx`), `packages/ui/src/components/file-tabs/`, `packages/ui/src/components/tabs/`

## Requirement

A new part of `@helios/ui`, `PieceStrip`, in `packages/ui/src/components/piece-strip/` (`piece-strip.tsx`, `piece-strip.stories.tsx`, `piece-strip.test.tsx`), exported from `packages/ui/src/index.ts`. It draws the strip of pieces of a playbook draft as the artboards draw it and knows nothing of the web, of stores or of routes.

1. `PieceStrip` is a labelled group (accessible name `Pieces of the playbook`) that lays its children in one row, wrapping to a second row when they do not fit.
2. `PieceStripItem` is one piece. It takes `kind` (`guide`, `analysis` or `report`), `name`, `selected`, `notRunning` and the usual button props. It shows the name and, under or beside it as the artboard draws, a second text: `Always` for the Guide, `Analysis` for an analysis, `Report` for a report. The Guide's name is whatever the caller passes (the web passes `Guide for the Assistant`).
3. The selected piece is drawn as the artboard's selected piece and carries `aria-current="true"`; the others do not.
4. A piece with `notRunning` is marked with the warning tone of the theme and its second text reads `Analysis · does not run` (or `Report · does not run`; derived copy, no board draws the strip of a piece that does not run); the same words are in its accessible name. The Guide never takes this mark.
5. `PieceStripAdd` is the last item: a quieter button reading `Add an analysis or a report` (the text is its children, so the caller can pass it). It only calls its `onClick`; the part opens nothing.
6. Every item is a real button: reachable with Tab in reading order, pressed with Enter and Space, with the focus ring of the library. No item is reachable only by pointer.
7. A Storybook story file shows: the Guide and one analysis with the analysis selected; the Guide, an analysis and a report with the report selected; the Guide selected; an analysis that does not run; only the Guide and the add button (the empty playbook). Light and dark come from the theme.
8. `.agents/skills/ui/SKILL.md` gains one row for the strip of pieces in its component table, and `packages/ui/README.md` lists the part where it lists the others.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `pnpm --filter @helios/ui check`, `test` and `build` are green.
2. The folder `packages/ui/src/components/piece-strip/` holds `piece-strip.tsx`, `piece-strip.stories.tsx` and `piece-strip.test.tsx`, and `packages/ui/src/index.ts` exports it.
3. The tests cover: the three kinds with their second text, the selected piece (`aria-current`), the piece that does not run (text and accessible name), the add button calling its handler, and pressing an item with the keyboard.
4. The story file holds the five stories of point 7.
5. The texts `Always`, `Analysis`, `Report` and `does not run` are in the part; the text `New` as a tag is not.
6. The component table of `.agents/skills/ui/SKILL.md` names `PieceStrip`.

## Constraints

- Colours, sizes and type only through the theme contract: no hex, no pixel font sizes outside the tokens. Light and dark from the theme.
- No card, no modal, no popover, no overflow menu. The strip has no control to remove a piece: pieces are removed by asking (decision 6).
- The mark of something new is the Assistant's orb of `analysis-versions` (`packages/ui/src/page/new-mark.tsx`) and it lives on the page, not in the strip. The artboard's `New` tag is stale copy and is not drawn.
- Vocabulary of AGENTS.md rule 9: playbook, Guide, Assistant; never "template", "chat", "import", "sync", "mapping".
- The existing `PieceLine` is not changed and not reused for this part (it draws the lines of what a playbook holds in the catalog).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Using the part in the web (ticket `02-analysis-as-piece`).
- The note `This analysis no longer runs` on the page of a piece (the web draws it; `03-pieces/02`).
- Dragging pieces to reorder them, a menu per piece, a count of pieces.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green; `pnpm --filter @helios/ui build` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets (the part logs nothing).
- Nothing committed; the report lists the files touched.
