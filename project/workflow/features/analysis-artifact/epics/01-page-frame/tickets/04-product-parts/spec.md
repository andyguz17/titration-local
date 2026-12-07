# Ticket 04 · The parts the product draws around a page

Feature: `analysis-artifact` · Epic: `01-page-frame` · Size: M · Depends on: none

## Read first

- `docs/modules/02-analysis/analysis-artifact/brief.md` (the feature)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (the contracts of this ticket come from it)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md` ("Patterns fixed here", Decision log v2) and `docs/design/modules/00-shell/brief.md` (point 4)
- `docs/design/mockups/conversation-first/project/Artifact-Open.dc.html`, `Artifact-Making.dc.html`, `Artifact-Updating.dc.html`, `Artifact-Source.dc.html` and the classes `cv-artf__head`, `cv-artf__t`, `cv-runline`, `cv-art`, `cv-live-tag`, `cv-new-tag`, `cv-files`, `cv-code` in `conversation-first.css`
- `packages/ui/src/components/split/split.tsx`, `tabs/segmented.tsx`, `code-editor/code-block.tsx` and `code-editor/highlight.ts`, `freshness/`

## Requirement

`@helios/ui` gains the parts of an artifact that are the product's, as the artboards draw them:

- `ArtifactHeader`: the icon of the kind, the title, one muted subtitle that may hold a link, a place for a status, the views, the actions and Close. Parts, not props for copy.
- `ArtifactStatus`: the small status beside the title. `tone` `working` (with the orb, as "Being made" and "Updating" are drawn) and `tone` `paused` (a quiet warning pair, for "Not finished").
- `ArtifactDataLine`: the line under the header, 38 px, muted, tabular.
- `ArtifactRow`: the row in the conversation that points at an artifact: icon, title, one muted line, and an `open` state; it is a link.
- `ArtifactFallback`: a title, one sentence and one action, centred in the body of the panel.
- `FileTabs`: the strip of files of Source (a name and a language beside it); beside it the library's read-only `CodeBlock`, which gains `jsx` as a language.
- `NewTag`: the small "New" mark.

Stories: `Patterns/ArtifactHeader` (Draft, Being made, Not finished, with Save to Library and More disabled), `Patterns/ArtifactRow` (Open, Closed), `Patterns/ArtifactFallback`, `Patterns/FileTabs` (a page in JSX and a calculation in SQL). One line each in the component table of the `ui` skill and the README.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the built library, then `@helios/ui` exports `ArtifactHeader`, `ArtifactStatus`, `ArtifactDataLine`, `ArtifactRow`, `ArtifactFallback`, `FileTabs` and `NewTag`.
2. Given `Patterns/ArtifactHeader`, story Draft, then it shows a title, a subtitle, a group Visual and Source, a button Save to Library, More and Close, in that order.
3. Given `Patterns/FileTabs`, then the selected file is shown as code with line numbers, nothing in it can be typed into, and JSX is coloured (a tag name and a string differ in colour).
4. Given `Patterns/ArtifactRow`, story Open, then the muted line reads "Analysis · open on the right"; story Closed reads "Analysis".
5. Every part is reachable by keyboard and has a visible focus ring; icon-only buttons have an accessible name (More, Close).

## Constraints

- Tokens only, light and dark, no hex. The header is flat: no card, no shadow (owner, 2026-11-17).
- Visual and Source are the square `Segmented` control; never tabs or pills.
- No "Edit" in the strip of files and no "About" file (pending row 258).
- Vocabulary of AGENTS.md rule 9: never "chat", "block" or "commit" in a name or a string.
- `Block` and the code editor are left as they are; the retired workbook still uses them.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Mounting any of this in the conversation page (`05-panel`).
- History in the views and the content of More (`analysis-versions`, pending row 213).
- Folding the `cv-*` styles into the Design System canvas (pending row 232).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
